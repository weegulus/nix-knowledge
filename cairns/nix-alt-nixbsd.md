+++
name = "nix-alt-nixbsd"
description = "NixBSD -- nixos-alike, last commit 2026-10-15"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# NixBSD

class: nixos-alike | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:43Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-10-15T15:36:19Z", "last_commit": "2026-10-15T15:36:19Z", "default_branch": "main", "stars": 1100, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/nix-community/nixbsd. Moved from nixos-bsd/nixbsd. MIT, 1100 stars, maintainers artemist and rhelmot. Last commit 2026-10-15 (GH API).
- "reproducible and declarable BSD, based on NixOS… Native FreeBSD Nix support is already upstream, and a fork is no longer necessary as of 2026". It still uses a nixpkgs branch https://github.com/rhelmot/nixpkgs/tree/freebsd-staging (README).

## deep dive (103-nixbsd.md, subagent report, URL per claim)

# 103. NixBSD

All facts were fetched on 2026-12-07/08 UTC through `gh api` and raw GitHub contents. Labels: **CONFIRMED** means I checked it this session against the API or the source. **MEASURED** means a CI or test result exists and I inspected it (none exists for this project, see section 4). **SELF-REPORTED** means only the project's prose says it.

## 1. What it is, who runs it, why

- Repo: https://github.com/nix-community/nixbsd. The old path `nixos-bsd/nixbsd` redirects to it (`gh api repos/nixos-bsd/nixbsd` returns `nix-community/nixbsd`). Created 2023-12-24. It has 1100 stars, 41 forks and 365 commits (`Link` header). GitHub description: "An unofficial NixOS fork with a FreeBSD kernel [maintainer=@artemist,@rhelmot]".
- Who: `artemist` (Artemis Tosini) has 199 commits and `rhelmot` (Audrey Dutcher) 149. `sky1e` has 8, `zowoq` 5, and 4 others have 1 each (`contributors`, CONFIRMED). These are two volunteers under the nix-community umbrella. On 2025-08-30, rhelmot wrote in issue #44: "I have been given a pretty unambiguous message from my day job I need to spend more time on it and less time on this. I will get back to doing this, but it may be several months to a year from now." (https://github.com/nix-community/nixbsd/issues/44)
- Why, in their words (README, https://github.com/nix-community/nixbsd/blob/main/README.md):
  > "NixBSD is an attempt to make a reproducible and declarable BSD, based on NixOS. Although theoretically much of this work could be copied to build other BSDs, all work thus far has been focused on building a FreeBSD distribution."
  > "Unfortunately, upstreaming NixBSD into NixOS would require a fair amount of reorganization and changes to init systems, so is unlikely to happen anytime soon."

## 2. Architecture

- Kernel and base: the FreeBSD kernel and userland, built from nixpkgs' `freebsd` package set. "There is no fork of freebsd-src ... The changes required to FreeBSD code are minimal and concern mostly the build system, so are included as patches in nixpkgs, or as calls to `sed`" (README). There are also `openbsd-base` and `openbsd-nginx` sample configurations, and an `openbsd-rc.nix` init module (`configurations/`, `modules/system/boot/init/`, CONFIRMED). The README says all work so far is on FreeBSD, so OpenBSD support is at best experimental (ASSUMED from that statement).
- Init and service manager: BSD `rc`. `modules/system/boot/init/freebsd-rc.nix` defines `freebsd.rc.conf` (rc.conf variables) and `freebsd.rc.services` ("List of services to run. See rc.subr(8)"). `openbsd-rc.nix` mirrors it with `openbsd.rc.services`. There is also `modules/system/boot/init/portable` and `modules/system/service/freebsd` (CONFIRMED). These come from the "start on modular services" work, PR #58, merged 2026-07-10. That PR builds on NixOS's portable "modular services", per issue #44.
- Bootloader: `boot.loader.stand-freebsd.enable` (base config). It boots via UEFI in the VM (README).
- How it relates to the NixOS module system (CONFIRMED from `modules/module-list.nix`):
  - It has its own module list with **45 modules imported unchanged** from nixpkgs (`"${extPath}/..."`, where `extPath = "${nixpkgsPath}/nixos/modules"`). These are nix.nix, nix-remote-build, shells-environment, assertions, ids, nixpkgs.nix, version.nix, bash, zsh, fish, git, vim, neovim, tmux, ca.nix, activatable-system, specialisation, efi.nix, etc.nix, fonts and others.
  - It also has **76 local module files** (`./...` entries), some copied from nixpkgs with modifications.
  - `modules/nixos-compat.nix` stubs `systemd.packages` and `security.sudo-rs` ("exists only for compatibility with NixOS modules and does not have any effect").
  - Services: `modules/services/networking` has only `dhcpcd.nix` and `ssh/` (`sshd.nix` reads `config.services.openssh`). Other dirs are `databases`, `desktops`, `web-apps`, `web-servers`, `x11`, `devd.nix`, `syslogd.nix`, `newsyslog.nix` and `fcron.nix`.
- Implemented features, from TODO.md (SELF-REPORTED checkboxes): activation, toplevel, VM image, rc, tmpfiles, bootloader, users, wrappers/sudo, ssh, networking, fstab, nix-daemon, hostname, syslog, sysctl, jails, switch-to-configuration, nixos-install and fsck.
- Not done (TODO.md, SELF-REPORTED): "restart-on-file-changed", xorg/wayland setup, GPU drivers, most Linux emulation, encrypted rootfs, pf/firewall, `nixos-generate-config` and an installer wizard.

## 3. Install / use (copied from their docs)

README "tldr":
```shell
# Build the VM and all dependencies, make sure Nix doesn't delete them
# Will likely take several hours
nix build .#base.vmClosureInfo --out-link .gcroots/vm
# Build the VM (actual build happened last step, should only take a few seconds)
nix build .#base.vm
# Run a VM
result/bin/run-nixbsd-base-vm
# login as root:toor or bestie:toor
```
> "Building `vmImageRunner` for a minimal configuration can take over 8 hours on a fast machine ... Just `base.vmClosureInfo` takes over 30GiB though" (README).

The README also gives `nix run 'github:nixos-bsd/nixbsd#extra.vm'` "to just build and try a VM ... but see the above warning about substituter trust". **That substituter was removed** by commit "flake: remove largely unusued substituter" (2026-09-11) and `flake.nix` no longer has a `nixConfig`/substituter (CONFIRMED by rg). The README's cache section is stale.

Example config, `configurations/base/default.nix` (abridged, CONFIRMED):
```nix
{ config, lib, ... }:
{
  nixpkgs.hostPlatform = "x86_64-freebsd";
  users.users.root.initialPassword = "toor";
  networking.dhcpcd.wait = "background";
  services.sshd.enable = true;
  boot.loader.stand-freebsd.enable = true;
  fileSystems."/" = { device = "/dev/gpt/nixos"; fsType = "ufs"; };
  fileSystems."/boot" = { device = "/dev/msdosfs/ESP"; fsType = "msdosfs"; };
}
```
The flake API is `lib.nixbsdSystem { modules = [ ... ]; }`, and sample systems are exposed as `nixosConfigurations.<name>` (`flake.nix`). As of 2026-10-13, `default.nix` also supports a `<nixpkgs/nixos>`-style build with `NIXOS_CONFIG`/`<nixos-config>` (commit "default.nix: support build like <nixpkgs/nixos>").

## 4. Compatibility

- nixpkgs: the README still says it uses the fork https://github.com/rhelmot/nixpkgs/tree/freebsd-staging. **That branch's last commit is 2024-05-13** (`gh api repos/rhelmot/nixpkgs/branches/freebsd-staging`). The current `flake.nix` uses **upstream** `https://channels.nixos.org/nixos-unstable-small/nixexprs.tar.xz`, locked 2026-07-23 (`flake.lock`, CONFIRMED). It switched from the fork in 2026: "flake: use nixpkgs master, it's less broken than staging" (2026-01-14), then "update nixpkgs" (2026-06-12). So the README's nixpkgs link is stale, and the project now tracks upstream unstable-small.
- Nix implementation: the README says "Native FreeBSD Nix support is already upstream, and a fork is no longer necessary as of 2026". This is CONFIRMED upstream. NixOS/nix `doc/manual/source/release-notes/rl-2.35.md` says: "Support FreeBSD `libjail` based sandboxing, add `x86_64-freebsd` to installer ... FreeBSD support is not as well-tested as Linux or macOS". In NixBSD:
  - commit "Use upstream nix" and "Remove unused lix flake" (2026-06-12);
  - zowoq's "remove cppnix input, update overlay to replace pkgs.nix with pkgs.nixVersions.latest" (2026-07-24);
  - open PR #64, "remove nix overlay, pkgs.nix is now 2.35" (2026-11-11).
- Carry-over from a NixOS config: low to moderate for generic settings (users, nix settings, shells, etc, fonts), via the 45 reused modules. Nothing systemd-specific carries over. Only a handful of services have BSD-rc implementations. Issue #46 shows plain nixpkgs packages failing with "infinite recursion" on FreeBSD. In that issue, rhelmot said: "I am completely lost as to how this ever worked" (2025-11-04).
- CI: **none in the repo.** There is no `.github` dir (404) and `actions/runs` shows 0 runs (CONFIRMED). `flake.nix` defines `hydraJobs`, but I found no public Hydra jobset. Open issue #61 reports `nix flake show` failing on `hydraJobs.tools`. Every "works" claim is SELF-REPORTED.

## 5. Features, limitations, known issues, maintenance

- Features (SELF-REPORTED): declarative FreeBSD with NixOS-style generations and `switch-to-configuration`; jails (`freebsd-jails` config); netboot (`freebsd-netboot` config); a graphical config sample; "chroot" nixpkgs with a shared store for Linux emulation.
- Open issues and PRs: 21 total, 15 issues and 6 PRs (CONFIRMED). Notable ones:
  - #46 nixpkgs packages hit infinite recursion
  - #47 pycairo build failure
  - #41 `nix shell` fails
  - #23 "dry activation is in fact very wet"
  - #29 firewall module
  - #36 "When will the project be ready to provide an .iso?"
  - unmerged PRs: #59 bootable ISO, #54 `nixos-generate-config`, #52 WIP installer ISO
- Activity: the last commit is 2026-10-15 (merge of PR #63 "direct-eval"). About 8 commits since June 2026, nearly all by artemist. It is maintained but slow. A maintainer said in 2025 that their time is limited.

## 6. License

MIT. `LICENSE`: "Copyright (c) 2024 Artemis Tosini, Audrey Dutcher, and NixOS/nixbsd contributors". The README adds: "Some modules are copied with modification from nixpkgs. The original files remain under the MIT License" (CONFIRMED).

## 7. When to pick it / when not

- **Pick it** to experiment with a declarative, Nix-managed FreeBSD in a VM, or to contribute to FreeBSD-on-nixpkgs. It is the only option in this group that changes the kernel. Since Nix 2.35 has upstream FreeBSD support, the project no longer needs a Nix fork, and it now builds on upstream nixpkgs unstable-small.
- **Don't pick it** for a daily driver or server:
  - there is no installer ISO and `nixos-generate-config` is not merged;
  - there is no firewall module and no GPU or desktop setup;
  - a minimal VM build takes 8+ hours and 30+ GiB;
  - there is no CI, and the README is stale on the nixpkgs fork and the cache;
  - there are known evaluation breakages for plain nixpkgs packages;
  - two part-time maintainers.
- None of a systemd-based NixOS config would carry over beyond generic options.

## Gaps

- I could not verify anything as building now: there is no CI and I ran no builds (by rule).
- Whether issue #46 (infinite recursion) is fixed on the current upstream unstable-small pin: not found. The issue is still open.
- The OpenBSD support level: I only saw that configurations and `openbsd-rc.nix` exist. I did not trace a commit history for them.
- I did not read the `doc/manual` content. I did not check whether the NixOS modular-services path (`modules/system/boot/init/portable`) can run unmodified upstream service modules.
- I did not search for a public Hydra jobset for `hydraJobs`.
