+++
name = "nix-alt-nix-on-droid"
description = "nix-on-droid -- nixos-alike (system layer), last commit 2026-10-26"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike-system-layer"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-on-droid

class: nixos-alike (system layer) | report status: active | runnable CLI: app | in nixpkgs: no

live repo status, read 2026-12-08T04:01:50Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-10-26T09:50:06Z", "last_commit": "2026-10-26T09:50:05Z", "default_branch": "master", "stars": 2227, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/nix-community/nix-on-droid, https://nix-on-droid.unboiled.info
- MIT. Last commit 2026-10-26 (GH API). "Nix-enabled environment for your Android device."

## deep dive (112-nix-on-droid.md, subagent report, URL per claim)

# 112. nix-on-droid -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output, CI run or file seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `master` HEAD ".github/workflows: update CI actions", Alexander Sosedkin, 2026-10-26
(`gh api repos/nix-community/nix-on-droid/commits`).

## 1. What it is, who runs it, why

- README: "Nix package manager on Android, in a single-click installable package. This is not full NixOS running inside
  Android, but you get easy access to nixpkgs' vast collection of (precompiled!) software and the best package manager
  under the sun. It's prototype-grade quality as of now, but hey, it works!"
  (https://github.com/nix-community/nix-on-droid/blob/master/README.md)
- "It does not require root, user namespaces support or disabling SELinux, but it relies on `proot` and other hacks
  instead. It uses a fork of Termux-the-terminal-emulator app, but has no relation to Termux-the-distro."
- Who: nix-community; repo description says "[maintainers=@t184256]" (Alexander Sosedkin). Contributors: Gerschtli 222,
  t184256 190, azuwis 11, zhaofengli 7; 24 total (`gh api .../contributors`). Repo created 2019-03-06. **MEASURED.**
- Docs/options: https://nix-community.github.io/nix-on-droid/ (HTTP 200). NixCon 2019 talk slides linked from README.

## 2. Architecture

- **Two parts** (README): "Nix expressions that generate a bootstrap zipball" and "A module system for configuring the
  local Nix-on-Droid installation directly on the device." Plus the Android app (fork of Termux's terminal,
  https://github.com/nix-community/nix-on-droid-app).
- **No real `/nix`**: the login script `exec`s `proot-static -b <installationDir>/nix:/nix ...`
  (`modules/environment/login/login.nix`, read). proot fakes paths in userspace ("think 'userspace chroot'"). proot is
  cross-compiled against bionic and cannot be built on device; its store path is hardcoded in
  `modules/environment/login/default.nix` and fetched from https://nix-on-droid.cachix.org/, which is why "every
  evaluation of a flake configuration will be executed with `--impure` flag" (README).
- **Bootstrap Nix**: `pkgs/nix-directory.nix` on master fetches `https://nixos.org/releases/nix/nix-2.20.5/nix-2.20.5-${system}.tar.xz`
  and initialises the db under proot (`nix-store --init`, `--load-db`). **MEASURED.** After bootstrap, `nix.package`
  defaults to `pkgs.nix` (`modules/environment/nix.nix`).
- **Module system**: own modules, not NixOS's (`modules/module-list.nix` tree: `build/activation.nix`, `environment/*`
  (etc, login, path, shell, networking, ca, android-integration, nix), `home-manager.nix`, `nixpkgs/*`, `terminal.nix`,
  `time.nix`, `user.nix`, `upgrade.nix`, `version.nix`). `evalModules` gets `class = "nixOnDroid"` (commit 2025-07-21).
  Option namespaces mirror NixOS (`environment.packages`, `environment.etc`, `nix.substituters`, `nix.registry`,
  `user.*`, `system.stateVersion`) but are reimplemented. **MEASURED** (tree + nix.nix).
- **No init / service manager.** There is no services module in the tree (MEASURED); nothing like systemd/launchd runs.
- **Activation** (`modules/build/activation.nix`): options `build.activation`, `build.activationBefore`,
  `build.activationAfter` (ordered fragments, e.g. `linkProfile`), producing `build.activationPackage`; `/etc` built
  as a package and linked. The issue #495 log shows the sequence: linkBinSh, linkUsrBinEnv, setPriorityHomeManagerPath,
  installLogin, installLoginInner, installPackages (`nix-env` into `nix-on-droid-path`).
- **home-manager** is a module option: `home-manager.config = ./home.nix;` (README).

## 3. Install / use

From README (copied):

- Install the app from F-Droid (https://f-droid.org/packages/com.termux.nix), "launch the app, press OK, expect many
  hundreds megabytes of downloads to happen." F-Droid API: suggested version `0.118.0_v0.3.7_nix` (code 188037)
  (`https://f-droid.org/api/v1/packages/com.termux.nix`). **MEASURED.**
- Config: `~/.config/nixpkgs/nix-on-droid.nix`:

```nix
{ pkgs, ... }:
{
  environment.packages = [ pkgs.vim ];
  system.stateVersion = "24.05";
}
```

- `nix-on-droid switch`, `nix-on-droid rollback`, `nix-on-droid help`.
- Flakes:

```nix
inputs = {
  nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.05";
  nix-on-droid = {
    url = "github:nix-community/nix-on-droid/release-24.05";
    inputs.nixpkgs.follows = "nixpkgs";
  };
};
outputs = { self, nixpkgs, nix-on-droid }: {
  nixOnDroidConfigurations.default = nix-on-droid.lib.nixOnDroidConfiguration {
    pkgs = import nixpkgs { system = "aarch64-linux"; };
    modules = [ ./nix-on-droid.nix ];
  };
};
```

  then `nix-on-droid switch --flake path/to/flake#device`. Templates: `nix flake init --template
  github:nix-community/nix-on-droid#advanced`.
- Build your own bootstrap (x86_64 host): `nix build ".#bootstrapZip-aarch64" --impure`, or `nix run ".#deploy" --
  <public_url> <rsync_target>`; proot: `nix build ".#prootTermux-aarch64"`.
- Not in nixpkgs (`pkgs/by-name/ni/nix-on-droid` 404). **MEASURED.**

## 4. Compatibility

- **Release status is the headline problem.** Latest release branch is `release-24.05`, last commit 2024-07-07
  "CHANGELOG.md: mark 24.05 as released" (`gh api .../branches/release-24.05`). The README still documents 24.05. There is
  a `prerelease-25.11` branch (last commit 2026-03-01: "update nixpkgs-for-bootstrap to 25.11", "update nix to 2.31.2"),
  4 commits ahead / 3 behind master, with draft PR #491 "Draft: prerelease-25.11". Open: #429 "Update to 24.11" (+27,
  2024-12-09), #493 "Bootstrap pre-release 25.11 fails to install", #516 "Update for Nix 2.34.3, nixos-25.11, LLVM 21
  cross-compilation", #518 "Failing package install using nixos-25.11 packages". **MEASURED.**
- Master's `flake.lock`: `nixpkgs` (unpinned `github:NixOS/nixpkgs` in flake.nix) locked 2024-02-17;
  `nixpkgs-for-bootstrap` pinned to rev `49ee0e94...` (locked 2024-07-06); `home-manager` locked 2024-03-03;
  `nixpkgs-docs` = `release-23.05`. **MEASURED.**
- **Newer nixpkgs breaks the default bootstrap**: #495 (open, +25) "Activation failed with nixos-unstable and 26.05":
  `error: getting pseudoterminal attributes: Permission denied` during `installPackages`; "It was fine with
  nixos-unstable from 2026-01-24". Master commit 2026-08-21 bumped proot-termux to unstable-2026-02-20; users report the
  updated bootstrap at https://nix-on-droid.unboiled.info/bootstrap/ (`bootstrap-aarch64.zip`, Last-Modified 2026-08-21)
  fixes it, while "the default `bootstrap-release-24.05` bootstrap ... failed"
  (https://github.com/nix-community/nix-on-droid/issues/495). **MEASURED** (issue text + HTTP headers).
- **Nix implementations**: bootstrap is CppNix 2.20.5 (master) / 2.31.2 (prerelease). `nix.package` is settable, so Lix
  could be configured in principle (ASSUMED); code search for "lix" in the repo: 0 hits. Determinate: not applicable
  (no installer path; not mentioned). Nothing tested beyond CppNix.
- **Architecture**: "It is only tested with aarch64 (64-bit ARM devices)"; i686 "no longer built"; 32-bit ARM won't work
  (README). Yet the CI emulator runs **x86_64** Android (API 29) and a `bootstrap-x86_64.zip` is published.
- **What CI demonstrates** (MEASURED, `.github/workflows/emulator.yml` + `gh api .../actions/runs`): weekly scheduled
  emulator tests (`cron: 0 0 * * 1`) on x86_64 API 29: `bootstrap_flakes`, `bootstrap_channels`, `poke_around`,
  `android_integration`, `test_channels_uiautomator`, `test_channels_shell`. Recent scheduled results: 2026-11-02
  failure, 11-09 failure, 11-16 failure, 11-23 success, 11-30 failure (`bootstrap_flakes` failed, rest cancelled),
  12-07 cancelled. The 2026-11-16 run (43803713752) failed `bootstrap_flakes`, `poke_around` and both channel
  tests. Cachix bootstrap build and lints pass. So the on-device path is **not reliably green**.

## 5. Features, limitations, maintenance

- Features: no root needed, nixpkgs binaries on Android, declarative env with generations/rollback, home-manager
  integration, flake or channel config, Android integration module (`environment/android-integration.nix`), custom
  bootstrap/channel URLs via `NIX_ON_DROID_CHANNEL_URL`, `NIXPKGS_CHANNEL_URL`, `NIX_ON_DROID_FLAKE_URL`.
- Limitations: proot overhead and quirks ("relies on proot and other hacks"), impure flake eval, no services, no
  termux-x11 / Termux:API (#305 +16, #421 +11 open), DNS from Android not picked up (#2, open since 2019), no superuser
  (#3). README tip: terminal freezes -> "Acquire wakelock".
- Android app: nix-on-droid-app last commit 2025-06-17 "nix flake init" (`gh api repos/nix-community/nix-on-droid-app/commits`),
  license NOASSERTION per GitHub.
- Maintenance (MEASURED): 2227 stars, 175 forks; 113 open issues, 25 open PRs, 101 merged PRs; commits in 2026: 3
  (Aug 21 x2, Oct 26). Effectively one active maintainer; release cadence stopped at 24.05.

## 6. License

MIT (`LICENSE`, "Copyright (c) 2019-2020 Alexander Sosedkin and other contributors"; README says 2019-2021). The app fork
is separate (GitHub: NOASSERTION; not read further).

## 7. When to pick it / when not

Pick it when: you want Nix and a declarative user environment on an unrooted aarch64 Android phone and accept prototype
quality. It is the only option in this group for Android.

Do not pick it when: you need a current nixpkgs out of the box -- the released branch is 24.05, the default bootstrap
breaks with nixpkgs from late January 2026 onward (#495) until you use the updated bootstrap, and 25.11 is still a draft.
No services, proot overhead, CppNix only, emulator CI mostly red over the last six weeks.

## Gaps

- Did not verify the updated bootstrap's Nix version (would require downloading a 37 MB zip; skipped per tmpfs rule).
- Whether `nix.package = pkgs.lix` works under proot: no report found. UNKNOWN.
- Did not read the CHANGELOG or the android-integration module body.
- Wiki success stories (https://github.com/nix-community/nix-on-droid/wiki) not read.
