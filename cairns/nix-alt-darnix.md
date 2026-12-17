+++
name = "nix-alt-darnix"
description = "Darnix -- nixos-alike, last commit 2026-08-28"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Darnix

class: nixos-alike | report status: active | runnable CLI: `nix run` | in nixpkgs: no

live repo status, read 2026-12-08T04:01:44Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-08-28T12:51:06Z", "last_commit": "2026-08-28T12:51:02Z", "default_branch": "nix", "stars": 69, "fork_of": "blacktop/darwin-xnu-build", "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/jonhermansen/darnix, https://darnix.net
- MIT. GitHub fork of blacktop/darwin-xnu-build. Last commit 2026-08-28 (GH API).
- "Boot a fully open-source Darwin system using Nix… Boots XNU… in QEMU" (README). Wiki: "alternative kernel, alternative PID 1".

## deep dive (104-darnix.md, subagent report, URL per claim)

# 104. Darnix

Researched 2026-12-08 through `gh api` and raw GitHub contents. Nothing was cloned, built or run.
Labels: **[code]** means the repository's code, tests or CI show it. **[docs]** means only the README or other prose says it.

Repo: https://github.com/jonhermansen/darnix (default branch `nix`). It is a GitHub fork of
https://github.com/blacktop/darwin-xnu-build (`gh api repos/jonhermansen/darnix` returns `fork: true`, parent
`blacktop/darwin-xnu-build`) [code].

## 1. Overview

- GitHub description: "Darwin system built with Nix" (https://api.github.com/repos/jonhermansen/darnix) [docs].
- README: "Boot a fully open-source Darwin system using Nix. One command, no macOS install required (beyond the build
  host)." (https://github.com/jonhermansen/darnix/blob/nix/README.md) [docs].
- README: "Darnix is a revival of the PureDarwin idea: run Apple's open-source XNU kernel with an entirely open userland
  managed by Nix. The long-term goal is a NixOS-style system on a Darwin kernel."
  (https://github.com/jonhermansen/darnix/blob/nix/README.md) [docs].
- The homepage set on the repo, https://darnix.net, returned GitHub Pages' "Site not found" 404 on 2026-12-08.

## 2. Design

- Kernel: Apple's XNU, from a patched fork https://github.com/jonhermansen/xnu/tree/nix. The flake pins `xnu-src` to
  `github:jonhermansen/xnu/nix` and pins Apple OSS inputs (bootstrap_cmds-138, dtrace-413, Libsystem-1356,
  libdispatch-1542.100.32 and others) from `apple-oss-distributions`
  (https://github.com/jonhermansen/darnix/blob/nix/flake.nix) [code]. The README says the version is
  "macOS 26.4 / xnu-12377.101.15" [docs]. The committed arm64 boot transcript prints "Darwin Kernel Version 25.4.0 ...
  DEVELOPMENT_ARM64_VMAPPLE" (https://github.com/jonhermansen/darnix/blob/nix/tests/boot-arm64.txt) [code].
- Init: there is no service manager. PID 1 is `nix/init.c`, a static no-libc binary installed as `/sbin/launchd`.
  It prints a banner, "Welcome to Darnix" and "DARNIX BOOT COMPLETE", then spins in `for (;;)`
  (https://github.com/jonhermansen/darnix/blob/nix/nix/init.c, `nix/default.nix` lines 523-541) [code]. The README
  says "There is no networking, no kext loading, and no userland beyond init." [docs].
- Root filesystem: an 8 MB HFS+ ramdisk built in the Nix sandbox with a patched `newfs_hfs` and `xpwn`'s `hfsplus`.
  A second "mockfs" GRUB entry uses the raw init binary as the ramdisk (README) [docs]. The `rootfs-hfs` and
  `rootfs-mockfs` packages exist in `nix/default.nix` [code].
- Boot: GRUB EFI (patched fork https://github.com/jonhermansen/grub/tree/nix) loads the kernel with `xnu_kernel64` and
  the ramdisk, inside QEMU (patched fork `github:jonhermansen/qemu/nix`) (flake.nix, README) [code].
- Relation to nixpkgs: the flake imports `github:NixOS/nixpkgs/master`. flake.lock pins rev `380d9786fd02` with
  lastModified 2026-05-25 (https://github.com/jonhermansen/darnix/blob/nix/flake.lock) [code]. nixpkgs supplies build
  tools only. The kernel, GRUB, QEMU and HFS come from the author's forks.
- Relation to the NixOS module system: none. No `evalModules`, `mkOption` or NixOS module appears in `flake.nix`,
  `nix/default.nix` or the recursive tree listing [code]. "NixOS-style system" is a stated long-term goal only [docs].
- Build: everything is built "under Nix's strict sandbox (`sandbox = true`)", and the Xcode SDK and KDK are wrapped as
  Nix derivations (README) [docs]. Commit "fixed-output xcode/kdk derivations, replace p7zip with undmg" on 2026-08-27
  (https://api.github.com/repos/jonhermansen/darnix/commits?sha=nix) [code].
- Systems: the flake builds for `aarch64-darwin` and `x86_64-darwin` and exposes `xnu-arm64`, `xnu-x86_64`,
  `run-arm64`, `run-x86_64`, `test-boot-*` and `checks.boot-*` (flake.nix, `nix/default.nix` lines 995-1048) [code].

## 3. Getting started

From the README (https://github.com/jonhermansen/darnix/blob/nix/README.md) [docs]:

```
nix run github:jonhermansen/darnix
```

```bash
nix build .#esp          # kernel + ESP + ramdisk
nix run                  # build and boot in QEMU
nix build .#xnu-x86_64   # just the kernel
```

The README says the build host must be "aarch64-darwin (macOS on Apple Silicon) with Xcode SDK" [docs]. The flake
also declares `x86_64-darwin`, and CI builds on a `macos-26-intel` runner
(https://github.com/jonhermansen/darnix/blob/nix/.github/workflows/boot-test.yml) [code]. No Linux host is supported:
the flake lists only Darwin systems [code].

## 4. Compatibility

- nixpkgs: follows `master`, pinned to 2026-05-25 (flake.lock) [code].
- Reuse of an ordinary NixOS configuration: none. There is no module system, no option set and no userland beyond the
  init stub [code]. Not found: any plan or document for NixOS configuration compatibility beyond the one-line goal.
- The README limitation "x86_64 only" disagrees with the code, which builds and boot-tests an arm64 (VMAPPLE) kernel too
  (`nix/default.nix`, `tests/boot-arm64.txt`, CI matrix `arch: arm64`) [code]. The README looks stale on this point.

## 5. Status

- What works, per the README: the kernel boots in QEMU, mounts HFS+ as root and runs a static init with serial output
  [docs]. The CI boot test checks the serial log for "Darwin Kernel Version", "hfs: mounted Darnix", "BSD root: md0",
  "load_init_program", "opened /dev/console", "Welcome to Darnix", "DARNIX BOOT COMPLETE" and the arch line
  (`nix/default.nix` lines 878-886) [code].
- CI: workflow "CI" (build both arches, then boot test both arches) concluded `success` on 2026-08-28
  (https://github.com/jonhermansen/darnix/actions/runs/33172798770) [code]. Earlier "Boot Test" runs on 2026-08-25 failed
  or were cancelled while the R2 binary cache was being wired up (`gh api repos/jonhermansen/darnix/actions/runs`) [code].
  CI substitutes from a private R2 cache (`s3://darnix-private`) [code]. Not found: a public binary cache.
- Documented limitations (README) [docs]: no networking, no crypto (corecrypto not loaded, hardcoded volume UUID), no
  kext loading, no ACPI (one CPU), and a macOS build host is required.
- "What's next" (README) [docs]: a toybox shell over serial, kext support, a native x86_64 build, a DMG installer for
  real hardware.
- Latest commit: 2026-08-28T12:51:02Z "rename workflow to CI, boot-test job to boot"
  (https://api.github.com/repos/jonhermansen/darnix/commits?sha=nix) [code].
- Commits on `nix`: 277, including upstream blacktop history. The first jonhermansen commit is 2026-05-09 "feat: add Nix
  flake for reproducible XNU kernel builds" (commits API) [code].
- Issues: disabled on the repo (`has_issues: false`). Pull requests: 0 open, 2 closed, both titled "feat: add x86_64
  support" (https://api.github.com/repos/jonhermansen/darnix/pulls?state=all) [code].
- Contributors (contributors API): blacktop 211 (upstream), jonhermansen 54, dependabot[bot] 7, jprx 5, so 4 in total
  and 1 working on the Nix side [code].
- Stars 69, forks 1 (repo API) [code].

## 6. License

- MIT. The LICENSE says "Copyright (c) 2023-2025 blacktop" and "Copyright (c) 2026 Jon Hermansen"
  (https://github.com/jonhermansen/darnix/blob/nix/LICENSE) [code].
- The README says "Darwin is licensed under the Apple Public Source License (APSL)" and that the project is not
  affiliated with Apple (README "Legal") [docs].

## 7. Fit

- Suits, per its own docs: experimenting with booting XNU from a reproducible, sandboxed Nix build in QEMU on a Mac, as
  a revival of the PureDarwin idea (README) [docs].
- Does not suit: anything needing a usable system. There is "no userland beyond init", no networking and no kexts
  (README) [docs], and init spins after printing its banner (`nix/init.c`) [code]. It needs a macOS build host
  (README, flake systems) [docs][code]. It has no NixOS module system [code].

## Gaps

- darnix.net returned 404, so no website docs were read.
- The repo has no wiki and issues are disabled, so there is no public bug tracker to measure.
- I did not read the patched xnu, hfs, grub and qemu fork histories beyond their flake pins.
- I did not check whether a public cache exists that would let a user avoid building XNU locally. CI uses a private R2
  store.
