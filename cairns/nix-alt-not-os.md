+++
name = "nix-alt-not-os"
description = "not-os -- nixos-alike, last commit 2026-07-06"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# not-os

class: nixos-alike | report status: active (low) | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:42Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-07-06T11:48:18Z", "last_commit": "2026-07-06T11:48:18Z", "default_branch": "master", "stars": 1027, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/cleverca22/not-os. MIT, 1027 stars. Last commit 2026-07-06 (GH API).
- "operating system generator, based on NixOS… small (47 MB), read-only squashfs for a runit-based operating system".
- The wiki lists the fork https://github.com/noteed/not-os (https://noteed.com/not-os/) as "Unmaintained". That fork's last commit is 2026-10-27 (GH API), which contradicts the wiki label.

## deep dive (101-not-os.md, subagent report, URL per claim)

# 101. not-os

All facts were fetched on 2026-12-07/08 UTC through `gh api`, raw GitHub contents and the project's Hydra JSON API at hydra.angeldsis.com. Labels: **CONFIRMED** means I checked it this session against the API, the source or a CI record. **MEASURED** means a CI build or test result exists and I inspected it. **SELF-REPORTED** means only the project's own prose says it.

## 1. What it is, who runs it, why

- Repo: https://github.com/cleverca22/not-os. Created 2016-06-03. It has 1027 stars, 44 forks and 129 commits (`Link` header, `page=129`). GitHub description: "An operating system generator, based on NixOS, that, given a config, outputs a small (47 MB), read-only squashfs for a runit-based operating system, with support for iPXE and signed boot."
- Who: Michael Bishop (`cleverca22`) has 103 commits. `fsagbuya` has 17, all in June 2026 (Zynq, SD boot, x86 boot fixes). `Mic92` has 7, `matthewbauer` 1 and `paumr` 1 (`contributors`, CONFIRMED). It is a personal project.
- Why, in the author's words (README, https://github.com/cleverca22/not-os/blob/master/README.md):
  > "not-os is a small experimental OS I wrote for embeded situations, it is based heavily on NixOS, but compiles down to a kernel, initrd, and a 48mb squashfs"
  > "there are also example iPXE config files, that will check the cryptographic signature over all images, to ensure only authorized files can run on the given hardware"
- The README is the whole documentation: three paragraphs. There is no manual.

## 2. Architecture

- Kernel and base: the Linux kernel from nixpkgs, via NixOS's `system/boot/kernel.nix`.
- Init: runit (`runit.nix`, CONFIRMED). `/etc/runit/1` generates the ssh host key, sets the hostname and optional static IP, symlinks `/bin/sh` and runs ntpdate. `/etc/runit/2` does `exec runsvdir -P /etc/service`. `/etc/runit/3` stops services, kills processes and unmounts.
- Its own small module set, built with `lib.evalModules`. `default.nix` (CONFIRMED) loads not-os's own `base.nix`, `system-path.nix`, `stage-1.nix`, `stage-2.nix`, `runit.nix`, `ipxe.nix` and `systemd-compat.nix`. It loads only six NixOS modules from nixpkgs:
  - `system/etc/etc.nix`
  - `system/activation/activation-script.nix`
  - `misc/nixpkgs.nix`
  - `system/boot/kernel.nix`
  - `misc/assertions.nix`
  - `misc/lib.nix`
  - plus `config/sysctl.nix`
- NixOS services do not work. `systemd-compat.nix` declares `systemd.services`, `systemd.user` and `systemd.tmpfiles` as untyped options with an empty `config`. Its comment reads `# TODO, it just silently ignores all systemd services` (CONFIRMED). Services are hand-written runit run scripts under `environment.etc."service/<name>/run"`. The built-in ones are `sshd`, `nix` (nix-daemon, which loads `nix-path-registration` into the DB once) and an optional `rngd`.
- Options of its own (`base.nix`): `not-os.nix` ("enable nix-daemon and a writeable store"), `not-os.rngd`, `not-os.sd` ("boot from an SD card (vfat /boot + ext4 root) instead of a squashfs store"), `not-os.simpleStaticIp` (hardcodes 10.0.2.15) and `networking.hostName`. `stage-2.nix` adds `devSize`, `devShmSize`, `runSize` and `boot.postBootCommands`.
- Outputs: `system.build.kernel`, `initialRamdisk`, `squashfs`, `runvm` (a QEMU script booting the squashfs as a read-only CD drive), `dist`, an iPXE script with `imgverify` signature checks (`ipxe.nix`), `rpi_image` and `zynq_image`.
- The built-in sshd config is hardcoded with `PermitRootLogin yes` and `PasswordAuthentication yes` (`runit.nix`, CONFIRMED). The sample `configuration.nix` ships the author's own SSH public keys for root.
- Missing compared with NixOS: nearly everything. There are no NixOS service modules, no `users.users` module, no `switch-to-configuration` and no generations or bootloader management. The root is a read-only squashfs (CONFIRMED by the module list; there is no users-groups.nix or top-level switchable-system).

## 3. Install / use

There are no install docs beyond the README. From the source (CONFIRMED by reading the files; no command is documented):
- `default.nix` takes `{ configuration ? import ./configuration.nix, nixpkgs ? <nixpkgs>, extraModules ? [], system, platform, crossSystem }` and returns `config` and `runner = config.system.build.runvm`.
- `base.nix` has the comment `# nix-build -A squashfs && ls -lLh result`.
- `flake.nix` pins `github:NixOS/nixpkgs/nixos-26.05`. It only exposes `packages.armv7l-linux.{rpi_image, rpi_image_tar, toplevel, zynq_image}`, cross-built from x86_64-linux, and `hydraJobs` for those. There is no x86_64 flake output, no `nixosModules` and no `lib`.

The `noteed/not-os` fork README (https://github.com/noteed/not-os) gives a usable walkthrough for its own variant: `nix-build --attr runvm`, then `./result`, then `ssh -p 2222 root@127.0.0.1`.

## 4. Compatibility

- nixpkgs: the flake pins `nixos-26.05` (lock rev `bd0ff2d3eac24699c3664d5966b9ef36f388e2ca`, lastModified 2026-06-08). The Hydra jobset `not-os/notos-unstable` builds `release.nix` against `https://github.com/nixos/nixpkgs nixos-unstable-small` every 3600 s. It is enabled (`/jobset/not-os/notos-unstable` JSON, CONFIRMED).
- CI results for the latest Hydra eval, 1632786 of 2026-12-07 (not-os `fa6ba60ab0` = current master HEAD, nixpkgs `81ce944571`). Status legend from NixOS/hydra `subprojects/hydra/sql/hydra.sql`: 0 = succeeded, 2 = dependency failed, 9 = unsupported system type. MEASURED:
  - x86_64-linux: `closureSizes.toplevel`, `initialRamdisk`, `squashed` and `dist_test` succeed (status 0).
  - i686-linux: all status 2. aarch64-linux and armv7l (`libraspberrypi`): status 9, so the Hydra has no builder for them.
  - `tests.boot.normalBoot.x86_64-linux`: **status 2 (dependency failed)**. The failed steps are `nixos-test-driver-normal-boot.drv` ("permanent failure"). The image builds, but the QEMU boot test does not run.
  - Last successful `tests.boot.normalBoot.x86_64-linux`: build 112836, finished **2022-02-03** (`/job/.../latest` redirect). The README's claim of "testing that it can boot under qemu" has not been true in CI for almost 5 years.
- Nix implementation: not specified. It uses plain `pkgs.nix` when `not-os.nix = true`.
- Carry-over from a NixOS config: essentially none. `systemd.services` is silently ignored and almost no NixOS modules are imported. You would rewrite services as runit scripts (CONFIRMED from `systemd-compat.nix` and `default.nix`).

## 5. Features, limitations, known issues, maintenance

- Features: the output is a tiny read-only squashfs ("47 MB" in the description, "48mb" in the README; SELF-REPORTED). It has netboot over iPXE with signed images, plus Raspberry Pi and Xilinx Zynq (armv7l) images and SD-card boot (added June 2026 by fsagbuya, PR #47).
- Open issues and PRs (9 total, CONFIRMED):
  - PR #48 `not-os.extraInit` (2026-07-21)
  - PR #34 "kexec nixos anywhere" (2024)
  - PR #21 "drop deprecated arguments to evalModules" (2022)
  - PR #9 (2018)
  - issue #22 CramFS (2023)
  - issue #16 NetBSD support (2021)
  - issue #6 (2018)
  - issue #4 kiosks (2018)
  - issue #2 "How to deploy this setup?" (2017)
- Activity: the last commit is 2026-07-06 (merge of PR #46). The 2026 burst is fsagbuya's embedded Zynq work. PRs have been open for years.
- Fork `noteed/not-os` (https://noteed.com/not-os/): "a branch of the not-os repository with some notes for myself (Thu)". It removed RPi and iPXE. It is 86 commits ahead and 74 behind upstream (`compare`). Real work stopped in 2022-12 ("Pin nixpkgs."). The only 2026 commit is 2026-10-27, "Close lis.". The wiki's "Unmaintained" label is fair.
- Downstream: vpsAdminOS (#102) says it is "based on NixOS and not-os" (vpsAdminOS README). In practice not-os is used as a pattern, not as a dependency.

## 6. License

MIT. `LICENSE.md` reads "The MIT License (MIT)", "Copyright © `2016-2020` `Michael Bishop`" (CONFIRMED). The GitHub API also says `MIT`.

## 7. When to pick it / when not

- **Pick it** as a reference or starting skeleton for a tiny, immutable, netbooted or embedded appliance image (iPXE with signature verification, RPi, Zynq) where you write every service by hand as a runit script anyway. Its small module set makes it easy to read and learn from how a NixOS-style system is assembled.
- **Don't pick it** as a NixOS replacement:
  - it ignores `systemd.services`;
  - it has no user, service or generation management;
  - its default sshd allows root password login;
  - its x86_64 boot test has failed in CI since 2022;
  - the flake only exports armv7l images.
- For a typical NixOS desktop, almost nothing would carry over.

## Gaps

- I did not download Hydra build logs (by rule). The root cause of the `nixos-test-driver-normal-boot.drv` failure is unknown.
- The squashfs size: the "47 MB"/"48mb" claim was not checked. Hydra's `closureSizes.squashed` build succeeded, but I did not read its size metric.
- Whether anyone besides fsagbuya (whose repos and affiliation I did not check) uses it in production: not found.
- The wiki page that labels the noteed fork "Unmaintained" was taken from the discovery report. I did not re-fetch it this session.
