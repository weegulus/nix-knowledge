+++
name = "nix-alt-asterinas-nixos"
description = "Asterinas NixOS -- nixos-alike, last commit 2026-12-08"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Asterinas NixOS

class: nixos-alike | report status: active | runnable CLI: ISO | in nixpkgs: no

live repo status, read 2026-12-08T04:01:45Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T02:24:09Z", "last_commit": "2026-12-08T02:24:08Z", "default_branch": "main", "stars": 5174, "fork_of": null, "license": "MPL-2.0"}`

## discovery report entry

- **URLs:** https://github.com/asterinas/asterinas, book https://asterinas.github.io/book/distro/index.html (cited in README, not fetched)
- MPL-2.0. Last commit 2026-12-08 (GH API).
- NixOS userland on the Asterinas Rust kernel; ISO installer. "Asterinas NixOS is _not_ an official NixOS project" (README).

## deep dive (105-asterinas-nixos.md, subagent report, URL per claim)

# 105. Asterinas NixOS

Researched 2026-12-08 through `gh api` and raw GitHub contents of https://github.com/asterinas/asterinas. The book
pages were read from their markdown sources under `book/src/`. Nothing was cloned, built or run.
Labels: **[code]** means the repository's code, tests or CI show it. **[docs]** means only the README, book or RFC says
it.

Asterinas NixOS lives inside the Asterinas kernel monorepo: `distro/` holds the NixOS configuration, installer and ISO,
`test/nixos/` holds the tests, and `book/src/distro/` holds the docs
(https://github.com/asterinas/asterinas/tree/main/distro) [code].

## 1. Overview

- Kernel project tagline: "Toward a production-grade Linux alternative—memory safe, high-performance, and more"
  (https://github.com/asterinas/asterinas/blob/main/README.md) [docs].
- Distro: "Asterinas NixOS is the first distribution for Asterinas. We choose NixOS as the base OS for its unparalleled
  customizability and rich package ecosystem. Asterinas NixOS is intended to look and feel like vanilla NixOS, except
  that it replaces Linux with Asterinas as its kernel."
  (https://github.com/asterinas/asterinas/blob/main/book/src/distro/README.md) [docs].
- Disclaimer: "Asterinas NixOS is _not_ an official NixOS project and has _no_ affiliation with the NixOS Foundation."
  (same page, and the README) [docs].
- Purpose: "Asterinas NixOS is not ready for production use. We provide Asterinas NixOS to make the Asterinas kernel more
  accessible ... In addition, Asterinas developers use this distro as a key development vehicle"
  (book/src/distro/README.md) [docs].
- Rationale: RFC-0002 (approved 2025-12-01) cites MVP reachability, working around Linux-compat gaps by patching
  packages, and a test vehicle for complex applications. It notes "Asterinas cannot load Linux kernel modules (`.ko`
  files)" (https://github.com/asterinas/asterinas/blob/main/book/src/rfcs/0002-asterinas-nixos.md) [docs].

## 2. Design

- Kernel: Asterinas, a Linux-ABI-compatible "framekernel" in Rust. The README says it "supports 240+ Linux system calls"
  [docs]. Deployment tiers: x86-64 Tier 1, Intel TDX, ARM64 and RISC-V 64 Tier 2, LoongArch 64 Tier 3 (README) [docs].
- Userland and module system: stock NixOS from nixpkgs. `distro/etc_nixos/configuration.nix` is an ordinary NixOS
  `configuration.nix` that imports `aster_configuration.nix`
  (https://github.com/asterinas/asterinas/blob/main/distro/etc_nixos/configuration.nix) [code].
  `aster_configuration.nix` imports `modules/core.nix`, `xfce`, `container.nix` and `systemd.nix`, applies 8 nixpkgs
  overlays (desktop, fastfetch, hello-asterinas, nixos-rebuild-ng, podman, switch-to-configuration-ng, systemd, jtreg),
  and declares `aster_nixos.*` options (kernel path, disable-systemd, stage-2-hook, log-level and others)
  (https://github.com/asterinas/asterinas/blob/main/distro/aster_nixos_installer/templates/aster_configuration.nix)
  [code].
- Init: systemd, patched. `systemd.package = pkgs.aster_systemd`. These are disabled as "currently do not work":
  coredump, oomd, logrotate, network-setup, resolvconf, systemd-random-seed, timesyncd and udev
  (https://github.com/asterinas/asterinas/blob/main/distro/etc_nixos/modules/systemd.nix) [code]. An
  `aster_nixos.disable-systemd` option comments out the systemd exec in stage-2 and runs a hook instead (`core.nix`)
  [code].
- Boot (`distro/etc_nixos/modules/core.nix`) [code]:
  - GRUB EFI, removable, with `boot.kernel.enable = false` and `boot.initrd.enable = false`.
  - A custom busybox initramfs whose `/init` mounts devtmpfs and devpts, mounts the root as **ext2**, then runs
    `switch_root` into the NixOS stage-2 `init`.
  - `system.systemBuilderCommands` writes `kernel-params` and links the Asterinas kernel and the custom initrd into the
    toplevel.
  - `nix.settings` sets `sandbox = false`, `require-sigs = false` and `build-users-group = ""`. The FIXME links issue
    #2672 for missing nixbld support.
- Installer: the ISO imports nixpkgs' `installer/cd-dvd/installation-cd-minimal.nix`, so it boots a Linux NixOS live
  environment (https://github.com/asterinas/asterinas/blob/main/distro/iso_image/default.nix) [code].
  `aster-nixos-install` partitions the disk (FAT32 ESP and ext2 root), then runs `nixos-install`
  (`distro/aster_nixos_installer/templates/aster-nixos-install`) [code].
- Binary caches: `aster-nixos-release.cachix.org` and `aster-nixos-dev.cachix.org` (flake.nix `nixConfig`) [code].

## 3. Getting started

End users, from https://github.com/asterinas/asterinas/blob/main/book/src/distro/README.md [docs]:

1. Run an Ubuntu container: `docker run -it --privileged --network=host ubuntu:latest bash`.
2. Install `qemu-system-x86 qemu-utils`.
3. Download the installer ISO from https://github.com/asterinas/asterinas/releases.
4. `truncate -s 10G aster_nixos_disk.img`.
5. Boot QEMU with `-enable-kvm`, the ISO as a CD-ROM and the image as a virtio disk.
6. Optionally edit `configuration.nix` in the home directory. "Not all combinations of settings in `configuration.nix`
   are supported by Asterinas NixOS yet."
7. `aster-nixos-install --config configuration.nix --disk /dev/vda --force-format-disk` (about 30 minutes).
8. `poweroff`, then boot the disk with OVMF and virtio devices. Use VNC if a desktop is enabled.

Kernel developers [docs]: in the dev container, `make nixos` (needs root for a loop device) or
`make iso && make run_iso`, then `make run_nixos` (same page).

Released ISO assets exist: `asterinas-nixos-0.19.0-x86_64.iso` (v0.19.0, 2026-10-12), plus 0.18.1 and 0.18.0
(https://api.github.com/repos/asterinas/asterinas/releases) [code]. Only x86_64 ISOs are published [code].

## 4. Compatibility

- nixpkgs: `github:NixOS/nixpkgs/nixos-26.05`. flake.lock pins rev `fd1462031fde` with lastModified 2026-07-19
  (https://github.com/asterinas/asterinas/blob/main/flake.nix, flake.lock) [code]. `distro/nixpkgs.nix` reads that same
  lock entry, so the distro uses the stable release branch [code]. The default `system.stateVersion` is `"26.05"`
  (configuration.nix) [code].
- Reuse of a NixOS configuration [docs]: the book says a user edits a normal NixOS `configuration.nix` and points to the
  NixOS manual. Only tested settings are documented, under "Popular Applications". That page lists verified packages in
  17 categories, including systemd, Nix, Podman, QEMU, NGINX, Redis, Xfce, Firefox, PyTorch and Ollama
  (https://github.com/asterinas/asterinas/blob/main/book/src/distro/popular-applications/README.md).
- Shown by code: the module set is upstream NixOS plus overrides. Linux-specific parts are switched off: kernel,
  initrd, udev, timesyncd, modprobe activation, the info docs that hit a "SIGBUS" in rebuild, and the Nix sandbox and
  build users (`core.nix`, `systemd.nix`) [code]. So configurations that rely on udev, kernel modules, the Nix sandbox
  or the disabled systemd units will not behave as on NixOS (inferred from those disabled settings).
- `nixos-rebuild test` is listed as verified usage. A commented-out warning says "`nixos-rebuild switch` is not yet
  supported" (https://github.com/asterinas/asterinas/blob/main/book/src/distro/popular-applications/nix-and-nixos-tools/README.md)
  [docs]. A `switch-to-configuration-ng` overlay exists (`distro/etc_nixos/overlays/`) [code].
- The root filesystem is ext2 only (installer `mkfs.ext2`, initrd `mount -t ext2`) [code].

## 5. Status

- Releases: v0.19.0 on 2026-10-12 announced "the first self-hosted build of Asterinas on Asterinas NixOS" (README
  News) [docs]. The self-host page says "This capability is still experimental" and has been verified only on x86-64
  (https://github.com/asterinas/asterinas/blob/main/book/src/distro/building-on-asterinas.md) [docs].
- Tests [code]: `test/nixos/tests/` has 20 suites, from `ai-and-machine-learning` and `drm` through `nix-and-nixos-tools`
  to `web-servers-and-proxies` (https://github.com/asterinas/asterinas/tree/main/test/nixos/tests). Workflows
  `test_nixos_full.yml`, `test_nixos_minimal.yml`, `test_nix_flake.yml` and `publish_aster_nixos.yml` exist.
- CI results [code]: the scheduled "Test AsterNixOS (full)" failed on 2026-12-04, 05, 06 and 07. On 2026-12-07 19 of 20
  jobs passed, and the one failure was "Test development-tools-go"
  (https://github.com/asterinas/asterinas/actions/runs/47862237929). Over the last 30 scheduled runs: 20 success,
  10 failure (workflow runs API). PR-triggered runs on 2026-12-07 succeeded.
- Documented and known gaps: issue #2672 (Nix build users), linked from `core.nix` [code]. Open issues include
  #3352 "After starting Asterinas NixOS, executing poweroff reports an error", #4070 "Wayland support",
  #3816 "e2fsprogs missing in asterinas OS image built from main branch", #3828 ext2 block allocation EIO after reboot,
  and #4011 "The current select-test-suite in Test AsterNixOS(full) is not accurate"
  (https://github.com/asterinas/asterinas/issues) [code]. 33 open issues match "nixos" in search [code].
- Latest commit: 2026-12-08T02:24:08Z "Enable the FIFO of NS16550A UARTs" (commits API) [code]. 5021 commits
  (`Link` header) [code].
- Open issues: 301. Open PRs: 192 (search API, 2026-12-08) [code].
- Contributors: 111 by GitHub login, 127 including anonymous (contributors API) [code].
- Stars 5175, forks 446 (repo API) [code].

## 6. License

- MPL-2.0 (repo API `license.spdx_id`, `LICENSE-MPL`, and the `# SPDX-License-Identifier: MPL-2.0` headers in `distro/`
  files) [code].

## 7. Fit

- Suits, per its docs: trying the Asterinas kernel in a VM as an "early adopter" or enthusiast, and serving kernel
  developers as a "development vehicle" for running real applications (book/src/distro/README.md) [docs]. The 2026
  priority is "standard and confidential virtual machines on x86-64" (README) [docs].
- Does not suit, per its docs: production ("not ready for production use") [docs]. The documented path is a QEMU VM
  only. Not found: any bare-metal install instructions. Its systemd units, Nix sandbox and kernel-module features are
  limited, as shown in section 4 [code].

## Gaps

- The rendered book at https://asterinas.github.io/book/distro/ was not fetched; the markdown sources were read instead.
- Not found: a per-option compatibility list of which NixOS modules work. The docs list verified packages, not modules.
- I did not read the `aster_systemd` overlay patches.
- I did not read the logs of the failing Go suite.
- Contributor counts are for the whole kernel monorepo, not the distro directory alone.
