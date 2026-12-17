---
source: cairns/installer-needed-for-boot.md
tags: [installer, neededForBoot, machine-id, dbus, dbus-broker, initrd, preservation, boot, nixos-generate-config]
type: reference
status: migrated
verified: 2026-08-17
---

# installer-needed-for-boot

> A fresh install wedges on a black screen. Root cause: nixos-generate-config drops neededForBoot, so a persistent volume never mounts in the initrd, /etc/machine-id dangles, dbus-broker exits 1 forever, and the failure erases its own evidence.

Measured 2026-08-17 in a qemu guest: the installed machine's fstab was read, `dbus.service` `Result=start-limit-hit` was read from systemd, the `neededForBoot` declaration was restored and the reinstalled system then booted to the login prompt.

A machine whose hardware config was regenerated with `nixos-generate-config` booted to a dead black screen. Kernel messages stopped around 6.3s and nothing else ever printed.

## The chain

1. `nixos-generate-config` overwrites a hand-written hardware config and **never emits `neededForBoot`**.
2. The filesystems that hold persistent state (the volume `/etc/machine-id` points into, for an ephemeral-root setup) lose it, so the generated fstab has no `x-initrd.mount` for them. `/nix` keeps it because NixOS forces `neededForBoot` there. Nothing else survives.
3. The persistent volume is therefore **not mounted in the initrd**. preservation's initrd tmpfiles seed (`f /sysroot/persist/etc/machine-id - - - - uninitialized`, with the volume at `/persist`) writes into the initrd's own tmpfs root, and the volume later mounts over that path in stage 2, hiding it.
4. `/etc/machine-id` is a preservation symlink to `/persist/etc/machine-id`. The target never exists, so the symlink dangles forever. `cat /etc/machine-id` gives `No such file or directory`.
5. With dbus-broker as the system bus (`ExecStart=...dbus-broker-launch --scope system --audit`, `Type=notify-reload`), `dbus.service` exits 1 every start. systemd records `ExecMainCode=1 ExecMainStatus=1`, `Result=start-limit-hit` after 12 attempts.
6. Everything ordered after dbus (the display manager, NetworkManager, polkit, every getty) never runs. The boot parks there permanently.

## Why it is hard to see

This failure destroys its own evidence, three separate ways:

- **A restart loop prints `OK`, not `[FAILED]`.** The console shows `Started D-Bus System Message Bus.` / `Starting D-Bus System Message Bus...` twelve times, so any check for `[FAILED]` passes. A serial log with zero `[FAILED]` lines does not show the boot was fine.
- **journald cannot write either.** It has no machine-id dir, so `journalctl -b` answers *"No journal files were found."* There is no log of the boot that failed.
- **The machine-id changes every boot.** systemd falls back to `Initializing machine ID from random generator` (once in the initrd, once in stage 2), so `/var/log/journal` accumulates a new machine-id directory per boot, none matching the running system.

## Proof, both directions

- Starting a bus by hand released the whole boot instantly: `Started Display Manager`, `Reached target Multi-User System`, `Reached target Graphical Interface`.
- Writing 32 hex chars to `/persist/etc/machine-id` and rebooting reached the display manager login. The black screen is not a display-manager or graphics problem.
- Deleting `/persist/etc/machine-id` and rebooting did **not** recreate it, which shows the initrd seed never reaches the volume.

## The fix: restore the declaration after generating the hardware config

The module's seed rule and its ordering are both correct: the unit that runs the `/sysroot` tmpfiles rules is `systemd-tmpfiles-setup-sysroot.service` (not `systemd-tmpfiles-setup.service`), it is `After=initrd-fs.target`, and `systemd-tmpfiles --create /tmp/seed.conf` on that exact rule returns 0 and creates the file. The only broken thing is that the persistent volume isn't in the initrd at all.

So after `nixos-generate-config`, re-add `neededForBoot = true;` to every `fileSystems."<mount>"` block that holds persistent state (see [[nixos-generate-config-drops-declarations]]). Read the list of mounts that need it BEFORE regenerating, while the original file still holds it.

## Related cairns

- [[nixos-generate-config-drops-declarations]]
- [[preservation]]
