+++
name = "nix-alt-nix-darwin"
description = "nix-darwin -- nixos-alike (system layer), last commit 2026-12-06"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike-system-layer"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-darwin

class: nixos-alike (system layer) | report status: active | runnable CLI: yes (`darwin-rebuild`, via flake) | in nixpkgs: no attr

live repo status, read 2026-12-08T04:01:48Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-06T21:22:10Z", "last_commit": "2026-12-06T21:13:54Z", "default_branch": "master", "stars": 6126, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/nix-darwin/nix-darwin, https://nix-darwin.org
- MIT, 6126 stars. Last commit 2026-12-06 (GH API).
- "Manage your macOS using Nix", NixOS-style modules for macOS (awesome-nix). No nixpkgs attr.

## deep dive (110-nix-darwin.md, subagent report, URL per claim)

# 110. nix-darwin -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output, CI run or file seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `master` at "services/aerospace: support new on-window-detected `if` syntax (#1851)", 2026-12-06
(`gh api repos/nix-darwin/nix-darwin/commits`). `version.json` on master: `{"release": "27.05", "isReleaseBranch": false}`.

## 1. What it is, who runs it, why

- README: "Nix modules for darwin, `/etc/nixos/configuration.nix` for macOS. This project aims to bring the convenience
  of a declarative system approach to macOS. nix-darwin is built up around Nixpkgs, quite similar to NixOS."
  (https://github.com/nix-darwin/nix-darwin/blob/master/README.md)
- Org: `nix-darwin` on GitHub; repo created 2016-10-16 (`gh api repos/nix-darwin/nix-darwin`). LICENSE "Copyright 2017
  <Daiderd Jordan>". Top contributors (`gh api repos/nix-darwin/nix-darwin/contributors`): LnL7 890, Enzime 414,
  emilazy 243, domenkozar 97, Samasaur1 89, malob 72, booxter 52; 288 contributors total (paginated count). **MEASURED.**
- Sites: https://nix-darwin.org (HTTP 200) and the manual at https://nix-darwin.github.io/nix-darwin/manual/index.html
  (HTTP 200); also `darwin-help` and `man 5 configuration.nix` locally (README).
- Support: Matrix `#macos:nixos.org`, dev `#nix-darwin-dev:nixos.org` (README).

## 2. Architecture

- **Module system**: its own module tree evaluated with nixpkgs' `lib.evalModules` (`eval-config.nix`, read). Base
  modules are `modules/module-list.nix` -- nix-darwin's own files (`./system`, `./launchd`, `./security/pam.nix`,
  `./nix`, `./homebrew.nix`, ...). `rg` for `nixos|modulesPath|nixpkgs/` in `module-list.nix` returned nothing: it does
  **not import NixOS modules**; it reimplements NixOS-shaped option namespaces (`environment.*`, `users.*`,
  `services.*`, `programs.*`, `nix.*`, `nixpkgs.*`, `system.*`). **MEASURED.** Tree counts: 50 files under
  `modules/services/`, 39 under `modules/system/` (incl. 21 `system.defaults.*` modules for macOS `defaults write`
  domains: dock, finder, NSGlobalDomain, trackpad, ...), 20 under `modules/programs/`, 84 under `tests/`
  (`gh api .../git/trees/master?recursive=1`).
- **Release coupling**: `eval-config.nix` asserts the nix-darwin release equals nixpkgs' `lib.trivial.release` on release
  branches (and `versionAtLeast` on master) and throws a long explanatory error otherwise; bypass with
  `enableNixpkgsReleaseCheck = false`. **MEASURED** (source).
- **Service manager**: macOS **launchd**. Options `launchd.daemons`, `launchd.agents`, `launchd.user.agents`,
  `launchd.envVariables`, `launchd.user.envVariables`, `launchd.labelPrefix` (`modules/launchd/default.nix`).
  The Nix daemon itself runs as launchd job `system/org.nixos.nix-daemon` and is `launchctl kill HUP`'d when
  `nix.conf`/`machines` change (`modules/nix/default.nix`).
- **Activation** (`modules/system/activation-scripts.nix`): one generated `activate` script, must run as root
  (`error: activate must be run as root`), that runs a **fixed, hardcoded list** of fragments in order: preActivation,
  checks, createRun, extraActivation, groups, users, applications, pam, patches, openssh, etc, defaults, userDefaults,
  launchd, userLaunchd, nix-daemon, time, networking, power, keyboard, fonts, nvram, mas, homebrew, postActivation; then
  `ln -sfn` to `/run/current-system` and a GC root at `/nix/var/nix/gcroots/current-system`. Only `preActivation`,
  `extraActivation`, `postActivation` are user hooks; there is no NixOS-style `deps` DAG. Issue #663 (open, +24):
  "`system.activationScripts` only runs specific hardcoded activation scripts ... there is no ordering control"
  (https://github.com/nix-darwin/nix-darwin/issues/663). The `extraUserActivation`/`preUserActivation`/
  `postUserActivation` options were removed with an assertion: "all activation now takes place as `root`".
- **Primary user**: options that used to apply to "the user running `darwin-rebuild`" now need `system.primaryUser`,
  described as "a transition mechanism ... will eventually be unnecessary and removed" (`modules/system/primary-user.nix`).
- **`darwin-rebuild`** (`pkgs/nix-tools/darwin-rebuild.sh`): builds `darwinConfigurations.<host>.system` via
  `nix build --json` (flakes) or `nix-build '<darwin>' -A system` (channels), sets the profile with
  `nix-env -p /nix/var/nix/profiles/system --set`, then runs `$systemConfig/activate`. Actions:
  `edit | switch | activate | build | check | changelog`, `--list-generations`, `--rollback`, `-p` profile name.
  `switch|activate|rollback|check` require root.
- **Homebrew**: `modules/homebrew.nix` drives Homebrew (activation fragment `homebrew`); it manages Homebrew, it does not
  install packages through Nix (ASSUMED from the activation ordering; module body not read).

## 3. Install / use

From the README (copied):

```bash
sudo mkdir -p /etc/nix-darwin
sudo chown $(id -nu):$(id -ng) /etc/nix-darwin
cd /etc/nix-darwin
nix flake init -t nix-darwin/master          # or nix-darwin/nix-darwin-26.11
sed -i '' "s/simple/$(scutil --get LocalHostName)/" flake.nix
sudo nix run nix-darwin/master#darwin-rebuild -- switch
sudo darwin-rebuild switch
```

Flake shape (README):

```nix
inputs = {
  nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
  nix-darwin.url = "github:nix-darwin/nix-darwin/master";
  nix-darwin.inputs.nixpkgs.follows = "nixpkgs";
};
outputs = inputs@{ self, nix-darwin, nixpkgs }: {
  darwinConfigurations."Johns-MacBook" = nix-darwin.lib.darwinSystem {
    modules = [ ./configuration.nix ];
  };
};
```

Set `nixpkgs.hostPlatform = "aarch64-darwin";`. Channels path also documented (`nix-channel --add
https://github.com/nix-darwin/nix-darwin/archive/master.tar.gz darwin`). Flake outputs (`flake.nix`): `lib.darwinSystem`,
`lib.evalConfig`, `overlays.default`, `darwinModules.{hydra,lnl,simple}`, `templates.default`, `packages.<sys>.darwin-rebuild`
(default). Uninstall: `sudo nix --extra-experimental-features "nix-command flakes" run nix-darwin#darwin-uninstaller`.
Not in nixpkgs (`pkgs/by-name/ni/nix-darwin` 404). **MEASURED.**

## 4. Compatibility

- **Branches**: `master` tracks `nixpkgs-unstable`; release branches `nix-darwin-24.11`, `-25.05`, `-25.11`, `-26.05`,
  `-26.11` exist (`gh api .../branches`). README: "26.05 was the last release to support Intel Macs. On Intel, use the
  `nix-darwin-26.05` branch with `nixpkgs-26.05-darwin`." Prerequisite: "a Mac with Apple silicon and either Nix or Lix."
- **CppNix**: CI installs `https://releases.nixos.org/nix/nix-2.35.3/install` via `cachix/install-nix-action@v30` on
  `macos-15` (`.github/workflows/test.yml`). Jobs: `nix flake check`, flake-parts composition test, a full
  install-against-channels + `darwin-rebuild switch` + uninstall, and a full flake install + switch + uninstall.
  Recent master runs all `success` (2026-12-04..06, `gh api .../actions/runs`). CI's nixpkgs comes from `flake.lock`:
  `nixpkgs-unstable` channel, `nixpkgs-27.05pre1133931.0239e8531fa8`, locked 2026-12-01. **MEASURED.** Only Apple silicon runners;
  no Intel, no Lix, no Determinate in CI.
- **Lix**: README *recommends the Lix installer* ("As the official Nix installer does not include an automated
  uninstaller ... we recommend using the Lix installer") and says "If you wish to use Lix instead of Nix, set
  `nix.package = pkgs.lix`". By default "nix-darwin manages the Nix installation ... and will default to upstream Nix."
  Lix is handled in code: known `nix.conf` hashes for "lix-installer 0.17.1" and "3.95.0", a `nix.custom.conf` hash for
  "Lix 2.95.1", and the Sequoia build-user repair hint points at `install.lix.systems` (`modules/nix/default.nix`,
  `modules/system/checks.nix`). Lix use is SELF-REPORTED + code-handled, not CI-tested.
- **Determinate**: activation **aborts** if `/usr/local/bin/determinate-nixd` exists: "Determinate detected, aborting
  activation ... set: nix.enable = false; ... Some nix-darwin functionality that relies on managing the Nix
  installation, like the `nix.*` options to adjust Nix settings or configure a Linux builder, will be unavailable."
  (`modules/system/checks.nix`). **MEASURED** (source). Issue #1749 (open, 2026-04-19): a user on the Determinate
  installer hit exactly this; the reply points to the Lix installer and the Discourse thread "Dropping upstream Nix from
  Determinate Nix Installer" (https://github.com/nix-darwin/nix-darwin/issues/1749). Related open: #1415 "Conflict with
  Determinate Nix with `nix.enable = false`", #1567, #1361.
- Pre-existing `nix.conf`: activation refuses to overwrite unknown content; it whitelists installer-generated hashes
  (official 2.0.1/2.4/2.33.3, DetSys 0.10-0.34, Lix). Unknown `nix.custom.conf` -> "aborting activation".

## 5. Features, limitations, maintenance

- Features: NixOS-like modules for packages, `/etc`, users/groups, PAM (`security/pam.nix` manages
  `/etc/pam.d/sudo_local` with `touchIdAuth`, `watchIdAuth`, `reattach` options; read), launchd services, macOS `defaults`, keyboard, fonts, nvram, power, networking, Homebrew/mas,
  `nix.linux-builder` (`modules/nix/linux-builder.nix`), home-manager usable as a module (not verified here).
- Known issues (`gh api search/issues`, top open by +1): #1041 Karabiner-Elements broken since v15 (+46); #149 "Allow
  enforcing linking etc when file exists" (+29, open since 2019); #1028 nushell as default shell (+26); #663 hardcoded
  activation scripts (+24); #479 `darwin-rebuild --target-host` (+24); #682 HOME mismatch (+23); #931 "Is nix-darwin
  installing a second Nix?" (+14). macOS-update breakage shows up as issues, e.g. #1544 "macOS Tahoe -- `sudo:
  darwin-rebuild: command not found`", #1577 "$TMPDIR issues on macOS 26".
- Maintenance (MEASURED): 6126 stars, 682 forks; 319 open issues, 175 open PRs, 684 merged PRs; last commit 2026-12-06;
  CI also auto-updates flake inputs and has a backport workflow (`.github/workflows/{update-flake-inputs,backport}.yml`).

## 6. License

MIT (`LICENSE`, "Copyright 2017 <Daiderd Jordan>"; `gh api` -> `MIT`).

## 7. When to pick it / when not

Pick it when: you manage a Mac and want NixOS-style declarative config (packages, launchd services, `defaults`, Homebrew)
from the same flake as your NixOS hosts. It is the de facto standard, large contributor base, CI does a real install and
switch on every PR.

Do not pick it (or plan around it) when: you run **Determinate Nix** and want nix-darwin to manage `nix.*` -- it refuses
unless `nix.enable = false`, and then `nix.*` options and the Linux builder are gone. On Intel Macs you are frozen on
`nix-darwin-26.05`. Expect NixOS modules not to drop in: it reimplements namespaces, it does not import NixOS modules,
and custom activation ordering is not supported (#663). Each macOS major release has broken something.

## Gaps

- Lix-as-`nix.package` and Intel are not CI-tested; whether they currently work is SELF-REPORTED.
- Did not read `modules/homebrew.nix`, `security/pam.nix` or the linux-builder module bodies.
- Governance (who has merge rights, release process): not found beyond contributor counts.
