---
source: cairns/impermanence-vs-preservation.md
tags: [impermanence, preservation, persist, tmpfs, ext4, nixos, comparison, systemd]
type: reference
status: migrated
verified: 2026-08-21
---

# impermanence-vs-preservation

> impermanence vs preservation, both mechanisms read from source: impermanence uses bash (chown at creation, --reference) via activation scripts and oneshot services; preservation is bashless systemd tmpfiles plus mount units, with permissions re-applied every boot and root:root defaults. Plus the tmpfs-root-on-ext4 no-repartition fact.

Both mechanisms read from source on 2026-08-21 (via `gh api`), not from training data: nix-community/impermanence @ 7b1d382 (`create-directories.bash`, `mount-file.bash`, `nixos.nix`) and nix-community/preservation @ 93416f4 (`lib.nix`, `options.nix`, `module.nix`, docs). See [[preservation]] for preservation in more depth; this is the contrast.

## The one-line difference

**impermanence uses bash and sets permissions at creation of the mount point. preservation is pure tmpfiles, so it is bashless, and as a consequence permissions are re-established every mount/boot rather than just at creation.** Otherwise they are largely interchangeable.

## impermanence, mechanically (nix-community/impermanence @ 7b1d382)

Bash. Two scripts, wired through NixOS activation + systemd:

- `create-directories.bash`: on first setup of a kept dir it does `mkdir --mode="$mode"` then `chown "$user:$group"` on the persistent copy, then syncs the live dir to it with `chown --reference="$realSource"` / `chmod --reference="$realSource"`. So ownership is copied FROM the saved persistent copy ONTO the live dir, AT creation time.
- `mount-file.bash`: per-file, either `mount -o bind` or `ln -s` (symlink) depending on method.
- Invocation (nixos.nix): dirs go through `system.activationScripts` (the bash `create-directories` run, ~line 310-341) + `systemd.mounts` for the binds; files go through oneshot `systemd.services` (`wantedBy = local-fs.target`, ~line 236-253) running `mount-file.bash`.
- Also supports non-NixOS via home-manager. Broader scope on purpose.

## preservation, mechanically (nix-community/preservation @ 93416f4)

No bash / no interpreter. `lib.nix` generates two things and `module.nix` wires them into `systemd.tmpfiles.settings` + `systemd.mounts` (and their initrd equivalents):

- `mkTmpfilesRules` -- tmpfiles `d`/`f`/`L` rules carrying explicit `user group mode`. systemd runs its tmpfiles pass EVERY boot, so ownership is re-stamped fresh each startup (that is the "re-applied every mount" property, straight from the mechanism).
- `mkMountUnits` -- systemd `.mount` units, `what` = persistent path, `where` = volatile path.
- `how` defaults to `bindmount` (dirs and files); `symlink` is the alternative.
- **Defaults everything to `root:root`** -- `options.nix` sets `defaultOwner = "root"`, dir mode `0755`, file mode `0644`. It will NOT guess a service's owner the way impermanence's `--reference` does. Non-root ownership must be declared explicitly (this is the trap that breaks services whose state directories belong to a service user when those directories are persisted without an owner -- see [[preservation]]).
- **Requires a systemd initrd** -- `module.nix` asserts `config.boot.initrd.systemd.enable`, refuses scripted initrd.
- NixOS-only. Narrower on purpose. Its own docs pitch it as a candidate for interpreter-less systems.

## Practical consequence of bashless

Because preservation is systemd-native, it can be debugged like any other unit (`journalctl`, `systemctl status`) instead of reading an activation script, and permissions are re-set every boot so they cannot silently drift. Both work; which to use is a preference.

## The tmpfs-on-ext4 fact (source: impermanence README @ 7b1d382)

You do NOT need a fresh NixOS install to start. impermanence's own README calls a **tmpfs root** "the easiest way to set up impermanence on systems which currently use ... ext4, xfs ... since you don't have to repartition." tmpfs = RAM, so the wipe is free. The drawbacks are theirs too: RAM-bound (big files and the nix store CANNOT live on the wiped root -- they need a real disk mount that survives), and a crash before you save to the persistent mount loses that data. The real work is not reinstalling, it is deciding where the nix store and the persistent mount sit on real disk once root goes to RAM.

## The three prerequisites (impermanence README)

1. A root filesystem that gets wiped on reboot (tmpfs = easiest for ext4; btrfs-subvolume-swap = disk-based alternative, keeps old roots).
2. At least one persistent mount for the keep-list.
3. The module (impermanence or preservation) to bind/symlink the kept paths back each boot.

## Related cairns

- [[preservation]]
