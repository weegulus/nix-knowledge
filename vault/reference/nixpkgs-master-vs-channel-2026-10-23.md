---
source: cairns/nixpkgs-master-vs-channel-2026-10-23.md
tags: [nixpkgs, master, nixos-unstable, channel, stalled, pin, initrd, cacert]
type: reference
status: migrated
verified: 2026-10-23
---

# nixpkgs-master-vs-channel-2026-10-23

> Measured on 2026-10-23: whether pinning nixpkgs master is a fix path while nixos-unstable is stalled, plus the scratch-copy method for evaluating a system against another nixpkgs revision without touching the live lock.

Measured 2026-10-23. Question: while `nixos-unstable` is stalled, does pinning nixpkgs master already ship the fixes wanted, and what would the move cost? The test was about content and evaluation, not cache state, since fixed code can be built locally.

Not done: any actual build or boot on master, and no check of why the channel was stalled.

## The channel was stalled (confirmed 2026-10-23 21:32Z)

- `nixos-unstable` head `02c087f3fe`, committed 2026-10-20T13:28:04Z, unchanged for three days.
- `nixpkgs-unstable` `5adc50831c` (2026-10-20 14:23) likewise.
- `release-26.05` moved (`da6dc0e7b2`, 2026-10-21 20:52).
- Master was 2,828 commits ahead and moving (its head changed between two queries minutes apart; the comparison used `ddfb7fb36398e0d35cb23d11bfb2524099db29c0`).
- The cacert bump (#576347) and its follow-up (#576481) both carry `10.rebuild-linux: 5001+`. Theory, not established: the stall is the resulting mass rebuild. Hydra's job state was not read.

## What master changed

**CA trust: nothing useful.** Master's `cacert` (3.131.1) was built from cache and its named entries diffed against the channel's bundle. The only difference: `emSign ECC Root CA - C3`, `emSign ECC Root CA - G3` and `emSign Root CA - C1` removed. Nothing added, no other root removed. The stock master bundle has 0 `Rejected for` entries. `Comodo AAA Services root` is still trusted in it and only becomes rejected through the NixOS module, whose hardcoded blacklist on master is just that one name (`ca.nix`, tagged CVE-2026-111943). Caveat: this is a name-level diff, so a trust-bit or distrust-after change on an existing root would not show.

**Versions and patches.** Of 57 packages compared, pin against master, 49 had identical versions and 8 differed by patch or minor bumps. The core libraries and every package matching an open security issue were identical. Of 51 packages whose patch lists were compared, 46 were identical. One package gained a webpki bump and a CA-fix patch with no version bump. **Same version does not mean no fix**, which is why patch lists should be compared as well as versions. Other differences were rebuild noise (store-hash prefixes only) or a dropped patch whose reason was not looked at.

## A system config can fail to evaluate on master

A dry-run of a NixOS system toplevel against master hit three blockers, in order, each found by running rather than reading:

1. `boot.initrd.systemd.enable = true;` fails: "can no longer be used since it's been removed. Scripted initrd has been removed."
2. nix-community/preservation `module.nix` line 21 has `assertion = config.boot.initrd.systemd.enable;` (message "This module cannot be used with scripted initrd"). Merely reading the removed option throws, so deleting line 1 does not fix it and the same error returns. Upstream HEAD was `93416f46` from 2025-09-09 with no fix to bump to; setting `assertion = true;` worked in the scratch copy. **Superseded 2026-10-26:** upstream merged PR 36 on 2026-10-25 (see [[preservation]]). Whether the toplevel evaluates on master after that was not retested, so this finding is stale, not disproven.
3. `initrd.verbose = false;` fails an assertion: "no longer has any effect; Scripted stage 1 has been removed".

After those, the dry-run exited 0. Evaluation only: nothing was built or booted, and the initrd change is unproven at runtime. A dry-run is also the cheap way to size the move, since it lists every derivation to build and every path to fetch.

## Method

1. `nix-prefetch-url --unpack --type sha256 https://github.com/NixOS/nixpkgs/archive/<sha>.tar.gz`, then `nix hash convert --hash-algo sha256 --to sri`.
2. Copy the config tree, without `.git` or other VCS metadata, into scratch. In the copy's lock, replace the nixpkgs entry with a tarball node carrying the archive URL, rev, narHash (the SRI hash) and any integer `lastModified`. nixpkgs tarballs ship `flake.nix` at the root, see [[nixpkgs-channel-tarball-pin]].
3. `nix build --dry-run --impure` on `config.system.build.toplevel` of the system, from the copy. Evaluation stops at the first error, so iterate; add `--show-trace` to find which module owns an assertion.
4. To test a patched input, point its lock node at a local directory (a path node) if the resolver accepts one.
5. For version and patch diffs use `lib.attrByPath path null pkgs` then `tryEval`. `builtins.tryEval` does **not** catch a missing attribute, so one wrong attribute name (`httpd` is `apacheHttpd`) kills the whole evaluation.
6. `patches` entries carry store-hash prefixes, so compare names with the prefix stripped.

## If master is ever needed

When `nixos-unstable` advances, bump normally. For one specific fix before that, an overlay or a per-package override from a pinned master is cheaper than moving the whole system. Moving to master means removing scripted-initrd options, handling the preservation assertion if that module is used, and expecting a large local build and download.

## Related cairns

- [[nixpkgs-channel-tarball-pin]]
- [[preservation]]
