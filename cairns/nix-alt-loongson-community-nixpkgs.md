+++
name = "nix-alt-loongson-community-nixpkgs"
description = "loongson-community/nixpkgs -- pkgset-fork (port), last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "pkgset-fork-port"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# loongson-community/nixpkgs

class: pkgset-fork (port) | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:58Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T02:29:07Z", "last_commit": "2026-12-07T18:23:42Z", "default_branch": "loong-master", "stars": 14, "fork_of": "NixOS/nixpkgs", "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/loongson-community/nixpkgs (branch `loong-master`), https://nix4loong.cn/en
- "Fork of Nixpkgs for porting to LoongArch64". Last commit 2026-12-07 (GH API).

## deep dive (124-loongson-nixpkgs.md, subagent report, URL per claim)

# 124. loongson-community/nixpkgs (Nix4Loong) -- project summary

Researched 2026-12-08 from public pages, the GitHub API and the project's Hydra JSON API only. Labels: **SHOWN** (the
repository, its CI, the compare API or a live HTTP response shows it) and **STATED** (only the project's docs say it).

Repo: https://github.com/loongson-community/nixpkgs (GitHub fork of NixOS/nixpkgs, default branch `loong-master`).
Docs: https://nix4loong.cn/en . Build farm: https://hydra.nix4loong.cn . Job definitions:
https://github.com/Nix4Loong/hydra-jobs . The fork's README is the unchanged upstream nixpkgs README
(`gh api repos/loongson-community/nixpkgs/readme?ref=loong-master`). **SHOWN**

## 1. Overview

- Repo description: "Fork of Nixpkgs for porting to LoongArch64" (`gh api repos/loongson-community/nixpkgs`). **SHOWN**
- "Nix4Loong is a community-driven project initiated by loongson-community, focused on bringing the NixOS Linux
  distribution and its package collection Nixpkgs to the new-world LoongArch architecture through comprehensive upstream
  integration." (https://nix4loong.cn/en) **STATED**
- Goals: "Provide NixOS installation images for LoongArch", "Ensure a certain proportion of Nixpkgs packages working on
  LoongArch", "Offer and maintain binary caches for LoongArch Nixpkgs", "Build bridges to enable the Nix community to
  participate in the development of the LoongArch ecosystem" (https://nix4loong.cn/en). **STATED**
- "Nix4Loong targets new-world LoongArch exclusively" and "is an independent open-source project with no affiliation to
  Loongson Technology. All work is done by community volunteers" (https://nix4loong.cn/en). **STATED**
- The fork exists "to manage modifications that cannot be upstreamed yet or are awaiting upstream acceptance"
  (https://nix4loong.cn/en/contributing). **STATED**

## 2. Design

- **Model: a small patch stack rebased onto upstream branches.** Each `loong-*` branch is an upstream branch plus a
  handful of commits, all with the same committer time (2026-12-08T22:33 on `loong-master`), which is what a rebase
  produces (`gh api repos/loongson-community/nixpkgs/commits?sha=loong-master`). **SHOWN**
- **Patch stack size (2026-12-08, compare API).** **SHOWN**

  | fork branch | upstream | ahead | behind | files changed |
  |---|---|---|---|---|
  | `loong-master` | `master` | 10 | 334 | 18 |
  | `loong-master-next` | `master` | 10 | 22 | 18 |
  | `loong-testing` | `master` | 11 | 334 | 31 |
  | `loong-staging-next` | `staging-next` | 11 | 449 | 20 |
  | `loong-release-26.11` | `release-26.11` | 11 | 45 | 20 |
  | `loong-release-26.05` | `release-26.05` | 29 | 90 | 38 |
  | `loong-release-25.11` | `release-25.11` | 20 | 0 (last commit 2026-07-08) | 27 |

  (`gh api repos/NixOS/nixpkgs/compare/<upstream>...loongson-community:nixpkgs:<branch>`)
- **Patch policy, as shown in commit titles.** Each patch is tagged: "(not upstreamed)", "(not upstreamable)",
  "(upstreaming in 426834)", "[hack]", "[testing]", "[staging]". On `loong-master`: `[hack] iso_graphical: enable on
  loongarch64-linux (not upstreamable)`, `[hack] make-disk-image: set touchEFIVars to true (not upstreamable)`,
  `luajit_loongson: init`, `qt6.qtwebengine: add loongarch64-linux support (not upstreamed)`, `typescript_5: disable
  dprint (not upstreamable)`, `llama-cpp: fix loongarch64-linux build (not upstreamed)`, `ghc: use quick flavour on
  loongarch64-linux` and others. `loong-release-26.05` also carries GHC LoongArch NCG and GHCi patches, Go `mcmodel`, and
  several "skip check on loongarch64" commits (compare API commit lists). **SHOWN**
- **What the patches touch on `loong-master`.** 18 files, including `lib/systems/flake-systems.nix` (+1),
  `nixos/release.nix` and `nixos/release-combined.nix` (+1 each), `nixos/lib/make-disk-image.nix`, the ISO module, GHC
  hadrian, qtwebengine, typescript, llama-cpp (compare API `.files`). **SHOWN**. The docs say the flake-systems change
  matters: "Many critical changes in loongson-community/nixpkgs's loong-master branch await upstreaming, including
  loongarch64-linux support for Flakes." (https://nix4loong.cn/en/usage) **STATED**
- **Contribution flow.** "fork the loong-master branch from loongson-community/nixpkgs, make your changes with testing,
  and submit a PR. After review, we'll help upstream your contributions to NixOS/nixpkgs."
  (https://nix4loong.cn/en/contributing) **STATED**
- **Build farm.** https://hydra.nix4loong.cn has projects `nix-installer`, `nix-loongarch-kernel`, `nixos-images` and
  `nixpkgs`. The `nixpkgs` project has jobsets `trunk-tarball`, `testing`, `release-26.11`, `unstable-next`,
  `staging-next-26.11`, `staging-next`, `release-26.05`, `trunk`, `staging-next-26.05` (Hydra JSON API, 2026-12-08).
  **SHOWN**. Jobset `trunk` is the flake `github:nix4loong/hydra-jobs?dir=nixpkgs/trunk`, checked every 1800 s, whose input
  is `github:loongson-community/nixpkgs?ref=loong-master` built for `system = "loongarch64-linux"` with `allowUnfree`
  (https://hydra.nix4loong.cn/jobset/nixpkgs/trunk, https://github.com/Nix4Loong/hydra-jobs/blob/main/nixpkgs/trunk/flake.nix).
  **SHOWN**. Latest trunk evals: 2026-12-07 03:13, 2026-12-08 03:49 and 16:21 UTC; eval 3408 lists 438 builds
  (https://hydra.nix4loong.cn/jobset/nixpkgs/trunk/evals, https://hydra.nix4loong.cn/eval/3408). **SHOWN**
- **Binary cache.** `https://cache.nix4loong.cn/nix-cache-info` 302-redirects to
  `https://mirrors.nju.edu.cn/nix4loong/store/nix-cache-info`, which serves `StoreDir: /nix/store`, `WantMassQuery: 1`,
  `Priority: 30` (curl, 2026-12-08). **SHOWN**. "the binary cache only includes a subset of Nixpkgs packages", listed in
  `nixpkgs/flake.nix` of Nix4Loong/hydra-jobs; "For desktop environments, currently only GNOME, KDE Plasma 6 and XFCE are
  pre-built." (https://nix4loong.cn/en/usage) **STATED**
- **Key rotation.** "Due to a recent upstream Hydra path traversal vulnerability (GHSA-rqvm-hhh5-vrx7), the previous
  signing key cache.nix4loong.cn-1 is considered compromised." Packages are dual-signed until December 10, 2026, after
  which `-1` signatures stop (https://nix4loong.cn/en/usage). **STATED**
- **Kernel.** A separate flake, https://github.com/Nix4Loong/nix-loongarch-kernel, carries patches not yet in mainline
  (Motorcomm YT6801 NIC, Loongson 3 HWMon, PixArt touchpad and others), pre-built in the cache
  (https://nix4loong.cn/en/usage). **STATED**
- **Release cadence.** Follows upstream: a `loong-release-XX.YY` branch per NixOS release. 25.11, 26.05 and 26.11 exist,
  and 25.11 stopped on 2026-07-08 (`gh api repos/loongson-community/nixpkgs/branches`, commits API). **SHOWN**

## 3. Getting started

From https://nix4loong.cn/en/usage and https://nix4loong.cn/en/installation . **STATED**

- Flake: "Use `github:loongson-community/nixpkgs` for Nixpkgs." (the default branch is `loong-master`, **SHOWN** by the
  repo metadata).
- Channel: `https://download.nix4loong.cn/nix-channels/loong-master`. It 302-redirects to
  `https://mirrors.nju.edu.cn/nix4loong/nix-channels/loong-master` (curl -I, 2026-12-08). **SHOWN**
- Substituter `https://cache.nix4loong.cn`, key `cache.nix4loong.cn-2:ezZrinY0iBgG5wY+KJOATVPjtNQnQI3skCWrur4rnPk=`.
- Nix on another LoongArch distro: `curl --proto '=https' --tlsv1.2 -sSf -L https://install.nix4loong.cn | sh -s -- install`
  (a modified NixOS/experimental-nix-installer, pre-configured for the cache).
- NixOS: graphical and minimal ISOs at
  `https://download.nix4loong.cn/nixos-images/loong-master/latest-nixos-{graphical,minimal}-loongarch64-linux.iso`, or
  in-place conversion with https://github.com/Nix4Loong/nix4loong-infect.
- Hardware floor: `-march=la64v1.0` with `fpu64` and `lsx`. Works on 3A5000, 3C5000, 3A6000, 3B6000, 3C6000, 2K3000;
  not on 2K0300 or MIPS-based Loongson such as 3A4000.

## 4. Compatibility

- Tracks upstream `master`, `staging-next`, `release-26.05` and `release-26.11`, with a separate branch per upstream
  branch (section 2 table). **SHOWN**
- How close: 10 to 29 extra commits per branch, rebased within the last day for `loong-master`, `loong-master-next`,
  `loong-release-26.11` and `loong-staging-next`, and within two days for `loong-release-26.05` (merge base
  2026-12-07T01:43) (compare API). **SHOWN**
- The docs say the fork is needed for flakes on loongarch64 until upstreaming lands (section 2). **STATED**
- The docs' branch list is out of date: the contributing page names only `loong-master` and `loong-release-25.11`
  (https://nix4loong.cn/en/contributing, "Last updated on April 29, 2026"). The repo has 26.05 and 26.11 branches, and
  Hydra builds 26.05 and 26.11 jobsets (section 2). **SHOWN** (the mismatch)
- The docs only document the `loong-master` channel and ISOs. A stable-release channel: not found.
- Upstream status per the docs: "Nixpkgs 25.11 ... initial support for native LoongArch compilation has been completed"
  and the default `march` is `la64v1.0` (https://nix4loong.cn/en). **STATED**

## 5. Status

- Latest commit: `loong-master-next` 2026-12-08T22:34:08Z, "haskellPackages.{alex,doctemplates}: disable optimization on
  loongarch64-linux"; `loong-master` 2026-12-08T22:33:16Z, same title (commits API). **SHOWN**
- Open issues: 8. Open PRs: 1 (#15 "latx: init at 1.6.4"). Closed issues: 8. Closed PRs: 3 (GitHub search API,
  2026-12-08). **SHOWN**
- Open issues worth knowing (https://github.com/loongson-community/nixpkgs/issues): #20 linuxPackages_latest 7.3.6 rejects
  `vm.mmap_rnd_bits=19/20`, "nixpkgs ASLR sysctl then breaks switch-to-configuration"; #18 `pkgs.mpv` cannot be evaluated
  on loongarch64 (deno/openjdk unavailable); #19 v2raya outdated; #17 Firefox runtime problems; #13 OpenSSL arch-specific
  optimisations; #4 OpenJDK build problems; #1 Haskell GHC build problems. **SHOWN**
- Contributors: the GitHub contributors list of a fork counts all of upstream. The fork-only commits are by Weijia Wang
  (wegank), darkyzhou and qbisi, with one upstream-authored cherry-pick (liberodark) (compare API). Issue and PR authors
  add HougeLangley and Aleksanaa. **SHOWN**
- Stars: 14 (`gh api repos/loongson-community/nixpkgs`). **SHOWN**
- Documented limitations: cache covers "a subset of Nixpkgs packages"; only GNOME, Plasma 6 and XFCE are pre-built;
  "many LoongArch-compatible packages in Nixpkgs haven't been thoroughly tested"; "Our current Loongson hardware can't
  fully meet the build demands"; few mirrors (https://nix4loong.cn/en/usage, https://nix4loong.cn/en/contributing).
  **STATED**

## 6. License

- nixpkgs fork: MIT (`gh api repos/loongson-community/nixpkgs`, `license.spdx_id`). **SHOWN**
- Website content: the footer reads "CC BY-NC-SA 4.0 2025 © Nix4Loong" (https://nix4loong.cn/en, page source). **SHOWN**

## 7. Fit

- Suits, per its docs: running Nix or NixOS on new-world LoongArch hardware at `la64v1.0` or above (3A5000 and newer),
  with pre-built installers, ISOs, a patched kernel and a cache for a subset of packages (https://nix4loong.cn/en,
  https://nix4loong.cn/en/installation, https://nix4loong.cn/en/usage). **STATED**
- Does not suit, per its docs: old-world LoongArch (Kylin, UOS), CPUs without LSX such as 2K0300 (use
  `pkgsCross.loongarch64-linux-embedded` instead), MIPS-based Loongson, and anyone who needs packages outside the
  pre-built list without building them locally (same pages). **STATED**
- Inferred from what is shown: on x86_64 or aarch64 there is nothing to gain. The patches only matter for
  loongarch64-linux, and some are "[hack]" changes to NixOS image modules. Inference from **SHOWN** facts.

## Gaps

- Hydra build success counts per eval (`nrSucceeded` was null in the evals list); a pass rate for the package set: not
  found.
- Which Hydra jobset feeds the `loong-master` channel and when the channel advances: not found.
- Whether stable-release channels or ISOs exist for 26.05 or 26.11: not found in the docs.
- Mirrors other than mirrors.nju.edu.cn: not found.
- The Chinese pages of nix4loong.cn were not read; only `/en`.
