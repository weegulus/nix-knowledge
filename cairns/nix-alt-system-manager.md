+++
name = "nix-alt-system-manager"
description = "system-manager -- nixos-alike (system layer), last commit 2026-12-08"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike-system-layer"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# system-manager

class: nixos-alike (system layer) | report status: active | runnable CLI: yes | in nixpkgs: yes, `system-manager` 1.1.0

live repo status, read 2026-12-08T04:01:49Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T01:12:36Z", "last_commit": "2026-12-08T00:41:53Z", "default_branch": "main", "stars": 1840, "fork_of": null, "license": "NOASSERTION"}`

## discovery report entry

- **URLs:** https://github.com/numtide/system-manager, https://system-manager.net
- Last commit 2026-12-08 (GH API).
- "Manage system config using nix on any distro". nixpkgs `system-manager` 1.1.0 (homepage system-manager.net).

## deep dive (111-system-manager.md, subagent report, URL per claim)

# 111. system-manager (Numtide) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output, CI run or file seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `f4fcf9d7` "Move main to Nixpkgs 27.05 (#610)", 2026-12-08 (`gh api repos/numtide/system-manager/commits`).

## 1. What it is, who runs it, why

- README: "System manager is a tool to configure Linux machines. Unlike Chef, Puppet and Ansible, it only controls a
  small subset, and most of its changes are done in an immutable layer, thanks to the power of Nix." ... "think of System
  Manager as being similar [to Home Manager], but for your entire machine." "System Manager builds on the many modules
  that already exist in NixOS." (https://github.com/numtide/system-manager/blob/main/README.md)
- Docs intro: "System Manager brings the power of NixOS-style declarative configuration to other Linux distributions."
  Audience includes "Sysadmins managing fleets of non-NixOS Linux servers" (`docs/site/explanation/introduction.md`).
- Who: Numtide (repo `numtide/system-manager`, created 2023-03-22). Top contributors: r-vdp 420, jfroche 187,
  github-actions[bot] 185, renovate[bot] 99, zimbatm 67, picnoir 41; 42 contributors total
  (`gh api repos/numtide/system-manager/contributors`). **MEASURED.**
- Funding: "sponsored by MSF (Doctors Without Borders) to help improve the management of Linux servers in remote
  environments"; Numtide sells commercial support (README).
- Docs: https://system-manager.net/main/ (HTTP 200), sources in `docs/site/`.

## 2. Architecture

- **Two binaries** (`docs/site/explanation/how-it-works.md`, crates in `crates/`): `system-manager` (CLI, unprivileged
  build) and `system-manager-engine` ("The privileged core that modifies the system"), both Rust.
- **Build**: evaluates `systemConfigs.<name>` (constant `FLAKE_ATTR = "systemConfigs"` in
  `crates/system-manager-engine/src/lib.rs`) to a store path containing packages, unit files and `/etc` entries.
- **NixOS module reuse** (`nix/modules/upstream/nixpkgs/default.nix`, read): it imports these **real NixOS modules** by
  path from `nixosModulesPath`: `misc/meta.nix`, `misc/ids.nix`, `security/acme/`, `security/sudo.nix`,
  `security/wrappers/`, `services/web-servers/nginx/`, `config/nix.nix`, `config/nix-channel.nix`,
  `config/nix-flakes.nix`, `config/nix-remote-build.nix`, `misc/nixpkgs-flake.nix`, `services/system/userborn.nix`,
  `system/build.nix` -- with a comment "TODO: how will we manage this in the long term?". It stubs NixOS options it
  does not implement (`boot` as `types.raw`, `system.activationScripts.users`, `system.preSwitchChecks`,
  `services.displayManager.hiddenUsers`, home-manager's `system.userActivationScripts`). Its own modules:
  `environment.nix`, `etc.nix`, `systemd.nix`, `tmpfiles.nix`, `auto-upgrade.nix`, plus wrappers for firewall, nginx,
  nix, openssh, ssh, sudo, userborn, users-groups and a sops-nix integration. **MEASURED.**
- **systemd**: reuses nixpkgs' `utils.systemdUtils` to generate units; `systemd.package` defaults to
  `pkgs.systemdMinimal` (only used for unit PATH, per a "TODO: this is a bit dirty" comment). It rewrites
  `multi-user.target`/`timers.target` to `system-manager.target` (`nix/modules/systemd.nix`), and that target is
  "wanted by" `default.target` (how-it-works doc). Drives the **host's systemd**; systemd is required.
- **Activation** (`crates/system-manager-engine/src/activate.rs`, read): pre-activation assertions (incl. the
  `/etc/os-release` distro check) -> `/etc` files linked/copied from `/etc/.system-manager-static` -> restart
  `sysinit-reactivation.target` -> restart `userborn.service` if present -> tmpfiles -> start/stop/restart systemd
  units -> write state JSON to `/var/lib/system-manager/state/system-manager-state.json`. Partial failures write
  partial state. Profiles at `/nix/var/nix/profiles/system-manager-profiles`, GC root
  `/nix/var/nix/gcroots/system-manager-current` (`lib.rs` constants). It refuses to clobber unmanaged `/etc` files
  ("Unmanaged path already exists in filesystem, please remove it", README).
- **Users**: via NixOS's `userborn` module (imported above).
- **Packages** land in `/run/system-manager/sw/bin`, added to PATH by `/etc/profile.d/system-manager-path.sh`.
- **Scope, in their words**: no bootloader, no kernel, "Files outside `/etc`" not managed (how-it-works).
  Rollback is "Service/package rollback", not full system (nixos-comparison doc).

## 3. Install / use

From the README (copied):

```bash
nix run 'github:numtide/system-manager' -- init          # writes ~/.config/system-manager/{flake.nix,system.nix}
nix run 'github:numtide/system-manager' -- switch --sudo
```

```nix
inputs = {
  nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
  system-manager = {
    url = "github:numtide/system-manager";
    inputs.nixpkgs.follows = "nixpkgs";
  };
};
outputs = { self, nixpkgs, system-manager, ... }: {
  systemConfigs.default = system-manager.lib.makeSystemConfig {
    modules = [ ./system.nix ];
  };
};
```

Module example: `nixpkgs.hostPlatform = "x86_64-linux"; environment.systemPackages = with pkgs; [ btop bat ];`.
Other distros: `system-manager.allowAnyDistro = true;` ("unsupported and untested"). Mismatched nixpkgs bypass:
`allowUnsupportedNixpkgs = true;` in `makeSystemConfig`. In nixpkgs: `pkgs/by-name/sy/system-manager/package.nix`,
`version = "1.1.0"`, `license = lib.licenses.mit` (curl of nixpkgs master). GitHub releases: v1.1.0 (2026-03-12),
v1.0.0 (2026-01-06). **MEASURED.**

## 4. Compatibility

- **Branches**: "the `main` branch tracks `nixos-unstable`, and each `release-XX.YY` branch tracks the matching Nixpkgs
  stable release"; table lists `release-26.11` and `release-26.05`; "When the inputs do not match, evaluation fails
  early" (README). Branches seen: `release-24.05`, `release-26.05`, `release-26.11` (`gh api .../branches`). Because it
  imports NixOS modules by path, "a given version only works with the Nixpkgs release it was developed against" (README).
- **Distros**: activation only allowed on Ubuntu, Debian and NixOS by default (`docs/site/reference/supported-platforms.md`);
  table: Ubuntu 22.04+ and WSL2 "Tested", Debian 13 "Tested", Fedora and Arch "Community". Not supported: non-systemd,
  macOS, BSD, per-user Nix.
- **What CI demonstrates** (MEASURED):
  - GitHub Actions `nix-build.yml` only does `nix-build` and `nix-shell` on `ubuntu-latest` with
    `NixOS/nix-installer-action@main`.
  - The real tests run on Numtide's buildbot (`nixbot.toml`: "Evaluate testFlake: parent flake checks plus the Ubuntu VM
    tests"; check runs from app `nixbot-numtide`). On PR #610's head, `nixbot/nix-build` reported **"244 attributes
    built"** with a table of `checks.<system>.container-<image>-<test>` entries; the visible (truncated) part shows ~27
    container tests each for `aarch64-linux` on debian-13, ubuntu-22_04, ubuntu-24_04, ubuntu-26_04 and for
    `x86_64-linux` on debian-13 and ubuntu-22_04, all "succeeded" (`gh api repos/numtide/system-manager/commits/<sha>/check-runs`).
    Test images: `["debian-13","ubuntu-22_04","ubuntu-24_04","ubuntu-26_04"]` (`lib/container-test-driver/images.json`).
    VM tests (`testFlake/vm-tests/`) iterate the same image list via `numtide/nix-vm-test`.
  - On pushes to main, nixbot mostly says "0 attributes built" (already built in the PR/merge queue, ASSUMED).
  - No Fedora/Arch in CI; issue #575 "Add fedora image to container CI" is open.
- **Nix implementations**: README "Nix should be installed with the nix-installer (https://github.com/NixOS/nix-installer).
  System manager is tested against Nix 2.32 and above installed via nix-installer." Tests download
  `nix-installer` release **2.35.4** (`lib/container-test-driver/nix-artifacts.json`, bumped by a weekly workflow).
  So CI tests CppNix only. **Lix and Determinate**: no mention in code or docs (code search "lix" hit only a contributor
  name in CHANGELOG). Issue #577 (open, 2026-10-06): the wrapper does `--prefix PATH : ${lib.makeBinPath [ nix ]}`, so
  "The bundled `nix` therefore always wins, even when the host already has its own Nix installation", naming
  "Determinate Nix", "Lix", distro Nix; the client version is picked by the config's nixpkgs pin while daemon, `nix.conf`
  and store belong to the host, and "Setting `nix.enable = false` ... still leaves you with the bundled client"
  (https://github.com/numtide/system-manager/issues/577). **MEASURED** (issue text); runtime effect UNKNOWN.
- It manages `/etc/nix/nix.conf` through the imported NixOS `config/nix.nix` if you let it; on first run it errors on an
  existing `nix.conf` and tells you to move it (README "Regarding the Error").

## 5. Features, limitations, maintenance

- Features: `environment.systemPackages`, `environment.etc`, `systemd.services`/timers, tmpfiles, users via userborn,
  sudo, security wrappers, nginx + ACME, openssh, firewall, sops-nix, auto-upgrade, remote deploy (`docs/site/how-to/deploy-remotely.md`),
  importing other NixOS modules (`how-to/import-nixos-module.md`), home-manager example.
- Limitations / open issues (top by +1, `gh api search/issues`): #221 "Support system.activationScripts" (+8), #227
  networking config (+6), #226 system fonts (+4), #83 "Arch Support" (+4, open since 2024-04), #212 "Use an overlay for
  /etc instead of the current stateful approach" (+3), #301 files in `/lib`/`/usr/lib`; #492 "Distro-provided bash, sh,
  mount, and umount are overriden in $PATH"; #115 "SELinux: `Unit system-manager.target not found`"; #603 CLI flags
  differ from `nixos-rebuild`/`darwin-rebuild`.
- Maintenance (MEASURED): 1840 stars, 75 forks, 43 open issues, 29 open PRs, 389 merged PRs; renovate + weekly flake-lock
  and Nix-version bump bots; main moved to Nixpkgs 27.05 on 2026-12-08.

## 6. License

MIT. GitHub reports `NOASSERTION` because `LICENSE` stacks copyrights: "Copyright (c) 2023 Ramses", "Eelco Dolstra and the
Nixpkgs/NixOS contributors", "Clan contributors" (container test driver derived from NixOS test-driver and clan-core),
under the MIT text. nixpkgs packages it as `lib.licenses.mit`. **MEASURED.**

## 7. When to pick it / when not

Pick it when: you have Ubuntu or Debian (incl. WSL2) machines you cannot reinstall and want NixOS-style systemd services,
`/etc` files, packages and users from the same Nix module code you use on NixOS, with generations. Container tests on
four Ubuntu/Debian images and two architectures back that up.

Do not pick it when: the host is not systemd, is Fedora/Arch/other (only an all-or-nothing `allowAnyDistro` escape
hatch, untested), or you need kernel/boot/filesystems. On a host running Lix or Determinate, expect the bundled CppNix
client to front-run the host's (#577). Pin nixpkgs to the matching `release-*` branch or evaluation fails. On NixOS
itself it is pointless ("If you're already running NixOS, you don't need System Manager").

## Gaps

- Full nixbot attribute list for PR #610 was truncated in the API response; x86_64 ubuntu-24_04/26_04 and VM-test results
  not seen.
- Did not read `etc_files.rs` or `services.rs` line by line.
- Whether it actually breaks against a Lix/Determinate daemon: no test or report found beyond #577. UNKNOWN.
- 72 "open issues" from the repo API includes PRs; search gives 43 issues + 29 PRs.
