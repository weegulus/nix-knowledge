---
source: cairns/preservation.md
tags: [preservation, impermanence, persist, tmpfs, nixos, initrd, machine-id]
type: reference
status: migrated
verified: 2026-09-07
---

# preservation

> Ephemeral-root persistence on NixOS with nix-community/preservation: live activation of new persist paths, the empty-seed trap and seeding drill, ownership of service dirs, machine-id handling, the initrd assertion and where writes outside persisted paths land.

Preservation (`nix-community/preservation`) is the successor to `nix-community/impermanence` for NixOS systems with a tmpfs root. It is pure systemd (tmpfiles.d and mount units, no bash activation scripts), which makes it easier to debug with journalctl and systemctl.

## Core configuration

- `preservation.enable = true`
- One or more storage roots (for example `/persist`), each a filesystem with `neededForBoot = true`.
- `commonMountOptions` replaces impermanence's `hideMounts = true`.
- Root as a tmpfs: `fileSystems."/" = lib.mkForce { device = "tmpfs"; ... }`.
- Per-module wiring: each module declares its own directories under `preservation.preserveAt."/persist"`, colocated with its config, and the module system merges them.

## A new persist dir goes live on activation, no reboot (source-grounded 2026-07-25)

Add a dir to `preserveAt."/persist".users.<u>.directories`, run a test or switch activation, and the bind mount comes up mid-switch. A reboot is not needed.

**Mechanism** (traced through switch-to-configuration-ng, nixpkgs rev `241313f4`, `main.rs:1241-1268`): every regular (non-initrd) preservation bind mount is a `systemd.mounts` unit with `DefaultDependencies=no`, `WantedBy=preservation.target` and `Before=systemd-tmpfiles-setup.service preservation.target` (verified with `systemctl show` on a mount unit). On switch, switch-to-configuration re-starts every active `.target` unit; the code comment says this is "to start ... any new dependencies (including new mounts and swap devices)." `preservation.target` is active (it is `WantedBy=sysinit.target`) and has no `RefuseManualStart` or `X-OnlyManualStart`, so it is restarted and pulls its new `Wants=`, the freshly added mount, into the start job. The `Before=sysinit.target` ordering is moot after boot, so the mount just happens. Mounts tagged `inInitrd = true` (for example machine-id) are the exception and only apply on reboot.

**The catch:** the mount lands `/persist/<dir>` over the existing volatile (tmpfs) dir at the same path. A process holding open file descriptors into the tmpfs copy gets shadowed underneath, which means corruption or confusion. For a live app's state dir: quit the app, seed `/persist/<path>` with the current data, then activate. The shadowed tmpfs copy keeps using RAM until the next reboot.

## First activation seeds a persist path EMPTY (confirmed on reboot 2026-08-08)

When a persist entry activates for the first time and `/persist/<path>` does not exist yet, preservation creates it **empty** and mounts it over the tmpfs location. It does **not** migrate the existing tmpfs content. Anything that lived only on tmpfs before that activation is gone.

The unit is a plain bind, with no copy step anywhere. Read from the built config (`config.systemd.mounts`, filtered on `where`), it has `where` as the user path, `what` under `/persist`, and `options=bind,...`. That is the mechanism behind every symptom below.

Symptoms:

- A config file that existed on tmpfs becomes a 0-byte file after the reboot that first activates its persist entry. Files written after activation persist fine.
- Several `files` entries added at once create zero-byte files mounted over live files. The originals are shadowed under the bind mount and unreachable without root.
- A directory added to the persist list while its live content sits on tmpfs gets an empty directory mounted over it on the next activation.

**The drill, in order. Getting it backwards is unrecoverable:**

1. Quit the application. Copying state out from under a running process is a torn write.
2. Copy the live directory to `/persist/<path>` first.
3. `diff -r` the two. "I copied it" and "it copied correctly" are different claims.
4. Then rebuild.

The trigger to key on is not "am I writing a persist entry" but "does this path already exist with data in it". For an app that has been run even once, it does. If a user's persist directory is owned by that user, seeding a user path needs no root.

### Verify the copy with checksums, not `du`

On a compressing filesystem, `du` reports allocated blocks after compression, so the same data can show very different sizes at source and copy while being byte-identical. Compare apparent size and file count, and a whole-tree `md5sum` of `find . -type f | sort | xargs md5sum`. `du -sh` is not a copy check in either direction.

### How to tell a persist entry took

```
findmnt -no SOURCE,TARGET | grep <name>
```

One line per persisted path. A missing line means the mount never came up and the app is writing to tmpfs. This happens when the running generation predates the edit that added the entry, so one directory is mounted and its sibling is not, and the data lands on the small root. `systemctl list-unit-files | grep <name>` shows which mount units the live generation actually knows about.

### A placeholder exists, so `exists()` is not a configured-yet test

Because preservation guarantees a placeholder, code that gates a feature on "does this file exist" reads the placeholder as present: an existence check on a zero-byte placeholder succeeds, so the feature appears enabled but has nothing behind it. **Gate on size, not existence,** for anything preservation manages as a `files` entry. This is true only for `files`: a `directories` entry seeds an empty directory, which an existence check also finds, but code usually iterates a directory rather than testing it.

## Home is not a bind, individual subdirectories are

On a tmpfs root, the home directory itself is not bind-mounted. Only the listed subdirectories are. A directory created for the first time under `~` has no mount, by definition, and lands on the small root tmpfs. Writing anything sizeable there fails with `No space left on device` once the root fills. This is a live-system event, not a next-boot one. Checking that `/persist/home/<user>` exists is not the test: it says the destination directory is there, not whether `~/<x>` is bind-mounted onto it.

`findmnt -no SOURCE,FSTYPE,TARGET <home directory>` returns nothing for the home directory, while the same command on a persisted subdirectory returns the persist filesystem. The one-line gate before writing anything sizeable:

```
df -h <the actual target path>
```

This differs from the seeding symptoms above: those are "seed before the mount shadows it", this one is "creating a new directory is not a persistence question answerable by looking at `/persist`". It recurs with tools that create directories on their own (config or cache directories under `~`).

## Service dirs need explicit ownership

**preservation's tmpfiles `d` rule defaults to `root:root 0755`** for plain string directory entries. impermanence used `chown --reference` to sync ownership from the persistent side; preservation does not.

Any service that runs as a non-root user and writes to its state dir must be declared with explicit user and group. Write the entry as an attrset with `directory` set to the state path (for example `/var/lib/<service>`), plus `user`, `group` and `mode = "0755"`.

Plain strings are fine where the service's own NixOS module creates the directory with correct ownership (tmpfiles rules or `StateDirectory`).

## Latent issue: conflicting entries across roots (PR #20/#21, unmerged when checked)

If the same directory path appears as an explicit entry in one `preserveAt` root and as an auto-generated `_intermediate` entry in another root, preservation emits conflicting tmpfiles `d` rules and hard-errors at evaluation time. This does not occur when the two roots' directory sets have no parent-child path overlap. Watch for it when persisting a subdirectory of `.cache` in `/persist`.

## machine-id (systemd v258+)

```nix
{ file = "/etc/machine-id"; how = "symlink"; inInitrd = true; }
```

Plus a separate tmpfiles seed in `boot.initrd.systemd.tmpfiles.settings."machine-id-init"` that creates `/sysroot/persist/etc/machine-id` with content `"uninitialized"` if it does not exist. systemd v258+ uses `O_NOFOLLOW` when creating machine-id; a symlink plus an "uninitialized" pre-populated file avoids the `O_CREAT|O_EXCL` failure path. Also `boot.initrd.systemd.suppressedUnits = ["systemd-machine-id-commit.service"]` and `systemd.services.systemd-machine-id-commit.unitConfig.ConditionFirstBoot = true`.

SSH host keys use `how = "symlink"` without `inInitrd`; ssh-keygen does not use `O_NOFOLLOW`, so symlinks are safe there.

### The seed silently depends on /persist being in the initrd (2026-08-17)

Both rules land in the initrd as expected:

```
'f' '/sysroot/persist/etc/machine-id' '-' '-' '-' '-' uninitialized
'L' '/sysroot/etc/machine-id' '0644' 'root' 'root' '-' /persist/etc/machine-id
```

The unit that runs them, `systemd-tmpfiles-setup-sysroot.service`, is correctly ordered: `After=initrd-fs.target`, `Before=initrd.target initrd-switch-root.target`, `ExecStart=systemd-tmpfiles --create --remove --boot --exclude-prefix=/dev --prefix=/sysroot`. Running that `f` rule by hand returns 0 and creates the file.

**None of that helps if `/persist` is not mounted in the initrd at all.** Drop `neededForBoot` and the fstab loses `x-initrd.mount`; the seed then writes into the initrd's own tmpfs root and the persist filesystem mounts over it in stage 2, hiding it forever. The symlink dangles, dbus-broker exits 1 in a loop, and the machine never boots, with no `[FAILED]` and no journal, because journald has no machine-id either. See [[installer-needed-for-boot]].

The unit is `systemd-tmpfiles-setup-**sysroot**.service`. The similarly named `systemd-tmpfiles-setup.service` is `Before=sysinit.target` and handles the initrd's own root; reading that one sends you down a wrong ordering theory.

## Interaction with a home-file linker (frozen symlinks)

Persisting a dir that also holds symlinks managed by a home-file module (hjem, for example) freezes those symlinks: with hjem's old default `clobberByDefault=false`, a symlink from a past generation persists on `/persist` and is not overwritten, so it never updates on rebuild. The fix is `hjem.clobberByDefault = true` (symlinks always relink) and `clobber = false` on the writable `type=copy` files. See [[hjem-clobber-persist]].

## initrd assertion (nixpkgs removed boot.initrd.systemd.enable)

nixpkgs removed `boot.initrd.systemd.enable`, and preservation's `module.nix` asserted on it, so merely reading the option threw. Upstream fixed it on 2026-10-25 (PR 36 "remove references to boot.initrd.systemd.enable", merge `65289a4`, upstream `main` at `00be7f7`); the README now says the module "aims to be compatible with nixos-unstable". A pin older than the fix needs the same change as a local patch.

A configuration that still sets the removed option needs that line removed as well.

## Related cairns

- [[hjem-clobber-persist]]
- [[installer-needed-for-boot]]
