+++
name = "nix-alt-vix"
description = "Vix -- nixos-alike, last commit 2026-11-21"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Vix

class: nixos-alike | report status: active | runnable CLI: ISO | in nixpkgs: no

live repo status, read 2026-12-08T04:01:53Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-11-21T18:10:17Z", "last_commit": "2026-11-21T18:10:08Z", "default_branch": "master", "stars": 4, "fork_of": null, "license": "ISC"}`

## discovery report entry

- **URL:** https://github.com/vix-project/vix. ISC. Last commit 2026-11-21 (GH API).
- "uses Void rootfs and Nix package manager". The installer creates `/etc/vix/flake.nix` and declarative generations (README).

(Guix System is covered under #7.)

---

## deep dive (116-vix.md, subagent report, URL per claim)

# 116. Vix

Researched 2026-12-08 through `gh api` and raw GitHub contents of https://github.com/vix-project/vix (default branch
`master`). Nothing was cloned, built or run.
Labels: **[code]** means the repository's code or tests show it. **[docs]** means only the README or `docs/runit.md`
says it.

## 1. Overview

- GitHub description: "Linux distribution with Nix, based on Void Linux rootfs"
  (https://api.github.com/repos/vix-project/vix) [docs].
- README: "Vix is a very secure Linux distribution which uses Void rootfs and Nix package manager."
  (https://github.com/vix-project/vix/blob/master/README.md) [docs]. Not found: any document, threat model or code
  substantiating "very secure".
- flake description: "Vix: declarative services and kernels on a running Void-based system"
  (https://github.com/vix-project/vix/blob/master/flake.nix) [docs].
- No homepage is set (repo API `homepage: null`) [code].

## 2. Design

- OS base: the Void Linux x86_64 rootfs. The `justfile` recipe `getroot` downloads `void-x86_64-ROOTFS-20250202.tar.xz`
  from repo-default.voidlinux.org. `merge` rsyncs the `over/` overlay on top. `base` runs `xbps-install` for xbps and
  elogind (https://github.com/vix-project/vix/blob/master/justfile) [code].
- Kernel: Void's by default. Kernel management through Nix is opt-in (`boot.kernel.enable`, `boot.kernelPackages`,
  `boot.extraModulePackages`, `hardware.firmware`). It reuses the existing GRUB config and copies kernel and initramfs
  pairs to `/boot/vix/kernels` (https://github.com/vix-project/vix/blob/master/docs/runit.md) [docs]. A `nix/kernel.nix`
  module and `tests/kernel.nix` exist [code].
- Init and service manager: runit, which Void ships. Services are declared as `services.runit.<name>` with `run`,
  `finish`, `check`, `environment` and `log`. They are placed under `/var/lib/vix/services` and linked into
  `/etc/runit/runsvdir/default` (docs/runit.md) [docs]. The module is `nix/modules/runit.nix` [code]. The README says
  "Nixpkgs provide no runit service definitions; Vix services are declared with its own modules." [docs].
- Nix: installed into the image with the NixOS nix-installer 2.35.2, run as
  `install linux --init none --enable-flakes`. The `vix-network` profile gets dbus, networkmanager, wpa_supplicant, iw
  and rtkit from `nixpkgs#` (justfile `install-nix`) [code].
- Module system: `vix.lib.vixSystem` is `pkgs.lib.evalModules` over Vix's own `packages.nix`, `runit.nix` and
  `kernel.nix` modules plus the user's (https://github.com/vix-project/vix/blob/master/lib/vix-system.nix) [code]. The
  docs say it runs "without NixOS or systemd modules" (docs/runit.md) [docs].
- Building and booting [docs]:
  - The ISO is built imperatively with `just iso` or `just metal` (chroot scripts and `boot/mkimage.sh`). It is not a
    Nix derivation [code].
  - `vix-install /mnt` writes `/mnt/etc/vix/flake.nix`, builds it and seeds the first generation (README).
  - On a running machine, `vix switch` builds `vixConfigurations.<host>.config.system.build.toplevel`, swaps runit
    services and the `vix-system` package profile, and records generations under `/nix/var/nix/gcroots/vix`
    (docs/runit.md).
  - A boot hook, `/etc/runit/core-services/99-vix.sh`, does boot selection and recovery (docs/runit.md).

## 3. Getting started

README "How do I install?" (https://github.com/vix-project/vix/blob/master/README.md) [docs]:

1. Clone the repo.
2. `just metal` produces `vix.iso`.
3. Flash it to a USB stick and boot it.
4. Log in as `root:vix` and partition the drive.
5. Mount root at `/mnt` and the ESP at `/mnt/boot`.
6. `vix-install /mnt`. "Vix installs only on UEFI/EFI systems. Legacy BIOS boot is not supported."
7. Optionally edit the machine flake, then reboot. Use `vix switch` afterwards.

On an existing Vix machine (README, docs/runit.md) [docs]:

```sh
nix profile add github:vix-project/vix#vix
vix init
# edit /etc/vix/flake.nix
vix switch
vix status
```

Not found: prebuilt ISO releases (releases API returns 0) [code].

## 4. Compatibility

- nixpkgs: `github:NixOS/nixpkgs/nixos-unstable`, locked rev `0bb8272318b4`, lastModified 2026-11-19 (flake.nix,
  flake.lock) [code]. The docs say "Package and kernel choices come from the flake's locked nixpkgs, independent of the
  host's channels or registry." (docs/runit.md) [docs].
- Reuse of a NixOS configuration: minimal. Only `environment.systemPackages`, a few `boot.*` kernel options and
  `hardware.firmware` share NixOS names [docs]. Services must be rewritten as `services.runit.*` [docs]. vixSystem loads
  no NixOS modules [code]. The docs say "Accounts, privilege dropping, daemon configuration files and service dependency
  ordering remain the administrator's responsibility." (docs/runit.md) [docs].
- Platform: `systems = [ "x86_64-linux" ]` (flake.nix) [code]. UEFI only (README) [docs].
- It coexists with Void: "Vix refuses to replace unmanaged runit entries, including existing Void services" and leaves
  `/etc/sv` unchanged (docs/runit.md) [docs].

## 5. Status

- Features [docs]: declarative runit services with readiness checks and timeouts, a system package profile,
  generations, `vix rollback`, `vix recover` after interrupted activation, declarative kernels with initramfs and GRUB
  entries (docs/runit.md).
- Tests [code]: flake checks `services`, `packages`, `scripts`, `activation`, `boot` and `kernel` (flake.nix). The docs
  say they use private runit supervisors, run `grub-script-check`, and build a Linux 6.12 fixture with `v4l2loopback`
  (docs/runit.md) [docs]. CI: none found. There is no `.github` directory (contents API 404) and the Actions runs API
  reports 0 runs [code].
- Documented downsides (README "Downsides of Vix") [docs]: "xbps is used for PAM stack and some other system-deep
  things (PM can be removed, but not the packages)". "Nix profiles are Nix profiles. Sometimes you need tinkering".
  There are no nixpkgs runit definitions. Other documented limits (docs/runit.md) [docs]: encrypted and network root
  setup is out of scope, and it "does not install GRUB or partition disks".
- Open issues: 0. Open PRs: 1, #7 "Super important 0day report policy" by g0551p, with an empty body
  (https://github.com/vix-project/vix/pulls) [code]. Closed PR #1 "Patched CVE-2026-60065" also has an empty body and
  was not merged [code]. Not found: any published advisory for that CVE ID.
- Latest commit: 2026-11-21T18:10:08Z "add packages functionality (and something)" by ProggerX (commits API) [code].
- Commits: 16. Contributors: 2 (ProggerX 9, g0551p 7) (contributors API) [code]. Created 2026-10-04. Stars 4, forks 1
  [code].

## 6. License

- ISC, "Copyright 2026 ProggerX" (https://github.com/vix-project/vix/blob/master/LICENSE) [code].

## 7. Fit

- Suits, per its docs: Void Linux users who want Nix-declared runit services, system packages and kernels with
  generations and rollback on a running machine, without reinstalling or adopting NixOS (README, docs/runit.md) [docs].
- Does not suit, per its docs: legacy BIOS machines, encrypted or network root setups, anyone expecting NixOS modules or
  nixpkgs service definitions, and setups where xbps must be fully gone (README, docs/runit.md) [docs]. It has no CI,
  two contributors and 16 commits [code], so it is young.

## Gaps

- The GitHub wiki is enabled (`has_wiki: true`) but was not checked for content.
- I did not read the `over/` overlay or `boot/mkimage.sh`, so the ISO's exact contents and boot chain are not summarised.
- The test files were listed, not read. The test coverage claims are as stated in docs/runit.md.
- Not found: a security policy or hardening code backing "very secure".
