---
source: cairns/nixos-generate-config-drops-declarations.md
tags: [nixos-generate-config, hardware-configuration, by-label, neededForBoot, swap, installer, awk, multiLineList]
type: reference
status: migrated
verified: 2026-09-15
---

# nixos-generate-config-drops-declarations

> nixos-generate-config only reports what it can see on a running mount. It cannot emit by-label devices, cannot know about neededForBoot, and cannot tell scratch swap from the machine's own, so anything that regenerates hardware-configuration.nix has to put those back from the config, every time. Plus the empty-swapDevices one-liner that truncates naive rewriters.

Measurement basis (2026-09-15): `nixos-generate-config.pl` was re-read off a pinned nixpkgs source: `findStableDevPath` at :367, the zram skip at :371, `multiLineList` at :590 and the `$fsAndSwap` template at :609. The truncation was reproduced on a fixture and confirmed with `nix-instantiate --parse`.

`nixos-generate-config` writes what it can observe about a mounted filesystem right now. Anything declarative that is not observable from the mount is simply gone. Three declarations are lost this way, all in the same place: a regenerated hardware configuration.

**Every one of them is a silent loss.** The generated file is valid Nix, it builds, and the system installs. The damage only shows up at the next boot or the next time the disk moves.

## 1. It can never emit a by-label device

`findStableDevPath` globs `/dev/disk/by-uuid` **before** `by-label` and returns the first hit, so a label is structurally unreachable. It is not a preference; it cannot happen. Why that matters: a UUID can cause issues when changing drives, so labels are worth keeping. Anything that wants labels has to rewrite the device line back to the label itself for every mount it knows should have one.

## 2. It has no idea `neededForBoot` exists

Nothing on a mounted filesystem says "this must also be mounted in the initrd." The generated file drops it, the fstab loses `x-initrd.mount`, and a filesystem such as a persistent-state volume stops existing during early boot, which can wedge the boot; the full failure chain is in [[installer-needed-for-boot]]. Anything that regenerates the file has to re-add `neededForBoot = true;` for every mount point that needs it.

## 3. It cannot tell scratch swap from the machine's swap, and records either by UUID

`nixos-generate-config` sees an active swap device and writes it into `swapDevices` by UUID (`nixos-generate-config.pl:367`, the same `findStableDevPath` as problem 1). Nothing on the device says whether it exists only so an install has room or whether it is the machine's permanent swap. **Only the configuration knows that**, which makes this the same shape as the other two: the generated file has lost a declaration, and the config is the only place to get it back.

It skips zram explicitly (`next if ($swapFilename =~ /^\/dev\/zram/);` at line 371), so a zram-only host generates an empty `swapDevices` and a partition-swap host does not.

**The repair:** write whatever swap device the host's configuration declares (by label), and `[ ]` when it declares none, rather than resetting `swapDevices` to `[ ]` unconditionally.

### The empty form is a one-liner, and that is a parsing trap

`multiLineList` (line 590) returns `" [ ]"` inline when the list is empty and a `\n    [ { ... }\n    ]` block when it is not. So the empty case is `swapDevices = [ ];` entire on one line, opening and closing bracket together, while the non-empty case spans three lines with the `];` on the last. Any rewriter that unconditionally starts skipping after the `swapDevices` match will, on the empty form, skip to the next `];` anywhere in the file, and the generated template puts only one-line attrs after `$fsAndSwap`, so it skips to EOF. Measured on a fixture: 16 lines out of 21 survived, `nixpkgs.hostPlatform` and the closing brace among the casualties, and `nix-instantiate --parse` rejects the result.

This stays latent when a swap device is always active at generate time (for example when swap is always enabled before generating), because then the multi-line form is always produced. It bites the first time the list is empty.

## The rule

**Treat generated output as a starting point that has lost information, never as the answer.** If your config declares something the kernel cannot see from a mount table, a regenerate will eat it, and the loss will be silent. Diff the generated file against the hand-written one for the same host before trusting it.

The corollary: fixups that run only on the **regenerate** path are never exercised by a test that keeps the existing hardware configuration. Any fixup applied only on one path needs a test that takes that path.

## Related cairns

- [[installer-needed-for-boot]]
- [[preservation]]
