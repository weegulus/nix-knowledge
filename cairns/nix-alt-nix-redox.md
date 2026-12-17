+++
name = "nix-alt-nix-redox"
description = "nix-redox -- nixos-alike, last commit 2026-12-06"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-redox

class: nixos-alike | report status: active | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:01:46Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T21:16:38Z", "last_commit": "2026-12-06T22:49:44Z", "default_branch": "main", "stars": 11, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/brittonr/nix-redox, https://nixredox.com/
- MIT. Last commit 2026-12-06 (GH API).
- "A complete Redox OS distribution, built from source with Nix". It runs `snix eval`/`snix build`/`snix system` inside the guest (README).

## deep dive (106-nix-redox.md, subagent report, URL per claim)

# 106. nix-redox

Researched 2026-12-08 through `gh api` and raw GitHub contents of https://github.com/brittonr/nix-redox, plus the
GitHub Pages site. Nothing was cloned, built or run.
Labels: **[code]** means the repository's code, tests or CI show it. **[docs]** means only the README or the `docs/`
prose says it.

## 1. Overview

- GitHub description: "Reproducible Redox OS built from source with Nix — one command boots a graphical desktop."
  (https://api.github.com/repos/brittonr/nix-redox) [docs].
- README: "A complete Redox OS distribution, built from source with Nix. One command boots a graphical Redox desktop."
  (https://github.com/brittonr/nix-redox/blob/main/README.md) [docs].
- README: "Every image component is a Nix derivation built from source, with no upstream Makefile or cookbook in the
  build path." [docs].
- Status line: "Alpha status. The VM build/run path, declarative system assembly, on-guest `snix` workflows, and
  self-hosting proofs are exercised. Bare-metal board support and some networking paths remain experimental." (README)
  [docs].
- Site: https://brittonr.github.io/nix-redox/ (200 on 2026-12-08) shows the same pitch and a browser "live lab". The
  README badge points to https://nixredox.com/, which did not resolve in DNS from this machine on 2026-12-08. Open
  issue #25 is "Set up nixredox.com as the canonical site and redirect nixredox.org" [code].

## 2. Design

- Kernel and OS base: Redox OS, a Rust microkernel OS. The kernel, relibc and redoxfs come from
  `gitlab.redox-os.org` git inputs (https://github.com/brittonr/nix-redox/blob/main/flake.nix) [code].
- Build layers (README) [docs]:
  1. Bootstrap: relibc, kernel and bootloader cross-compiled with `-Z build-std`.
  2. Userspace: Rust crates as per-crate derivations through unit2nix; C libraries through a clang cross-compiler with
     relibc as the sysroot.
  3. Assembly: "a NixOS-style module system" produces the root tree, initfs and a GPT disk image with an ESP and RedoxFS
     root.
- Module system: not the NixOS one. It is adios (https://github.com/adisbladis/adios) via the `adios-flake` input.
  Modules live in `nix/redox-system/modules/` (activation, boot, networking, services, users, snix and 16 others), and
  `services.nix` starts with `adios:` and uses `adios.types` (https://github.com/brittonr/nix-redox/tree/main/nix/redox-system/modules)
  [code]. Option paths are adios-style strings such as `"/environment"`, `"/networking"` and `"/services".ssh`
  (README example) [docs].
- Init and services: Redox's own init. `build/init-scripts.nix` renders services from `/services`, `/networking`,
  `/graphics`, `/audio`, `/snix` and `/iroh`, sorts them by their `after` dependencies, and gives them numeric
  prefixes (10-79) as init.d scripts. It notes that "TOML unit files replaced" `init.toml`
  (https://github.com/brittonr/nix-redox/blob/main/nix/redox-system/modules/build/init-scripts.nix) [code].
- Nix in the guest: snix (https://snix.dev/), patched for Redox (`snix-redox/`). `snix system rebuild`, `generations`,
  `switch --rollback`, `gc` and `install` manage the running system "in the style of `nixos-rebuild`" (README) [docs].
- Host side: `redox-rebuild` with build, switch, image, export, list-generations and rollback (README,
  `docs/redox-rebuild.md`) [docs].
- Boot and run: UEFI bootloader, kernel and initfs, in QEMU (graphical) or Cloud Hypervisor (headless) (README) [docs].
- NixOS host integration: `nixosModules.default` provides `programs.redox` (host tools) and `services.redox-vm` (a
  systemd unit that boots a profile in a VM) (https://github.com/brittonr/nix-redox/blob/main/docs/nixos-integration.md)
  [docs]. The doc says the eval tier includes "a NixOS module evaluation check" for its defaults [docs].

## 3. Getting started

From https://github.com/brittonr/nix-redox/blob/main/README.md [docs]:

- Requirements: "an `x86_64-linux` host with Nix flakes enabled, KVM access (`/dev/kvm`), roughly 10 GB of disk space,
  and a graphical display for the desktop runner."
- `nix run github:brittonr/nix-redox`. Log in as `user` / `redox`.
- From a checkout: `nix run .`, `nix run .#headless`, `nix run .#run-redox-minimal`, `nix run .#run-redox-self-hosting`.
- Disk image: `nix build` (graphical) or `nix build .#diskImage`.
- Without flakes: `nix-build` and `nix-shell`, with inputs pinned by Nixtamal.

Install (https://github.com/brittonr/nix-redox/blob/main/docs/install.md) [docs]: "The supported alpha path is a VM".
USB or bare metal is "experimental": download a release image or `redox-rebuild export`, verify with `sha256sum -c`,
then `sudo nix run .#redox-install -- write --image ... --device /dev/sdX`. "There is no partition wizard yet."

Release assets exist: v0.1.2-alpha (2026-11-11, prerelease) ships `redox-graphical.img`, `redox-minimal.img` and
`SHA256SUMS` (https://api.github.com/repos/brittonr/nix-redox/releases) [code]. Binary cache:
`https://nix-redox.cachix.org`, declared in `nixConfig` (flake.nix) [code].

## 4. Compatibility

- nixpkgs: `github:NixOS/nixpkgs/nixos-unstable`, locked rev `d233902339c0`, lastModified 2026-05-15 (flake.nix,
  flake.lock) [code]. nixpkgs is the host toolchain. The guest packages are nix-redox's own cross-built derivations, not
  nixpkgs packages for Redox (README build layers) [docs].
- Reuse of a NixOS configuration: none directly. The guest is configured through adios modules with their own option
  paths, not NixOS options [code]. The README notes "Redox Ion is not POSIX shell" (alpha limitations) [docs].
- What it does reuse is the NixOS module system on the host, through the exported `nixosModules.default` [docs].
- Host Nix versions: "CI publishes images for Nix 2.24.9 and 2.35.1. Store paths are version-dependent, so use a
  matching Nix for cache hits" (README) [docs].
- Host platform: `x86_64-linux` is supported. `aarch64-linux` outputs are experimental "unless explicitly validated"
  (https://github.com/brittonr/nix-redox/blob/main/docs/alpha-release.md) [docs].

## 5. Status

- Features in alpha scope (docs/alpha-release.md) [docs]: QEMU graphical and headless runs, disk-image builds,
  declarative configuration, on-guest `snix system rebuild` with generations and rollback, package install and remove
  through the build bridge, and the self-hosting image with in-guest Rust compilation.
- Claimed test results: "self-hosting 86/86, native rebuild 134/134 across three cold boots, and Snix sandbox 19/19"
  (README, pointing to `docs/self-hosting/latest-success.md`) [docs]. Tiered gates `test-quick`, `test-host`,
  `test-cross` and `test-vm` exist as flake apps (README) [docs].
- CI [code]: on 2026-12-06 the push to main passed all four workflows: CI, Self-hosting proof, Binary cache and Website.
  Some PR runs of CI failed the same day (`gh api repos/brittonr/nix-redox/actions/runs`). The README says the live
  three-boot proof needs "a self-hosted KVM runner; standard GitHub-hosted runners do not expose `/dev/kvm`" [docs].
- Documented limitations (alpha-release.md "Known alpha limitations") [docs]:
  - The self-hosting proof can run for hours.
  - Bare metal is hardware-specific and experimental (GMKtec, LattePanda, N100).
  - HTTPS and cache behaviour depend on CA bundle handling.
  - QEMU boot can report a missing initfs log service, an aborted `fbbootlogd` and audio readiness failures.
- Open issues worth knowing [code] (https://github.com/brittonr/nix-redox/issues):
  - #30 "Roadmap: build all of Redox and nix-redox inside a running nix-redox guest", with sub-issues #33-#40 (build
    relibc, LLVM, rustc and cargo in the guest; write disk images from the guest).
  - #42 "Snix: evaluate flake inputs as flakes".
  - #29 "Stage0 bootstrap ... from the hex0 seed".
  - #50, a native-wasm browser boot spike.
  - The README notes that system-rebuild proofs "still use the seed binary", not the guest-built Snix [docs].
- Latest commit: 2026-12-06T22:49:44Z "Merge pull request #52 from brittonr/native-store-tools-20261121" (commits API)
  [code]. The repo was pushed 2026-12-08 (repo API `pushed_at`).
- Commits: 733. Contributors: 1 (brittonr, 733 commits) (contributors API) [code].
- Open issues: 15. Open PRs: 3 (search API) [code]. Stars 11, forks 1 [code]. Created 2026-02-18 [code].

## 6. License

- MIT, "Copyright (c) 2026 brittonr" (https://github.com/brittonr/nix-redox/blob/main/LICENSE) [code]. The README says
  "Components built from upstream projects retain their own licenses; Redox OS is predominantly MIT-licensed." [docs].

## 7. Fit

- Suits, per its docs: running and experimenting with a reproducible, source-built Redox system in a VM on an x86_64
  Linux host with KVM; declarative Redox configuration with generations and rollback; and Redox self-hosting work
  (README "Project status", alpha-release.md) [docs].
- Does not suit, per its docs: bare-metal use beyond the listed experimental boards, hosts without KVM, aarch64 hosts
  (experimental), and reusing NixOS configurations or nixpkgs packages directly inside the guest [docs][code]. It is
  alpha [docs].

## Gaps

- nixredox.com did not resolve here, so only the GitHub Pages site was checked.
- I did not read `docs/self-hosting/latest-success.md` run IDs, so the 86/86, 134/134 and 19/19 figures are taken as
  stated.
- I did not open the failing PR CI runs from 2026-12-06 to see which tier failed.
- Not found: how many Redox packages exist in total. The README lists categories, not a count.
