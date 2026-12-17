+++
name = "nix-alt-vpsadminos"
description = "vpsAdminOS -- nixos-alike, last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# vpsAdminOS

class: nixos-alike | report status: active | runnable CLI: yes (osctl etc.) | in nixpkgs: no

live repo status, read 2026-12-08T04:01:42Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T22:35:01Z", "last_commit": "2026-12-07T15:38:17Z", "default_branch": "staging", "stars": 190, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/vpsfreecz/vpsadminos, https://vpsadminos.org
- Ruby/Nix, MIT. Last commit 2026-12-07 (GH API).
- "Host for Linux system containers based on NixOS, ZFS and LXC". Wiki: "based on NixOS and not-os".

## deep dive (102-vpsadminos.md, subagent report, URL per claim)

# 102. vpsAdminOS

All facts were fetched on 2026-12-07/08 UTC through `gh api`, raw GitHub contents and https://vpsadminos.org pages. Labels: **CONFIRMED** means I checked it this session against the API, the source or a CI record. **MEASURED** means a CI run result exists and I inspected it. **SELF-REPORTED** means only the project's prose says it.

## 1. What it is, who runs it, why

- Repo: https://github.com/vpsfreecz/vpsadminos. Created 2017-11-03. The default branch is `staging`. It has 190 stars, 32 forks and 5933 commits (`Link` header). GitHub description: "Host for Linux system containers based on NixOS, ZFS and LXC". Docs are at https://vpsadminos.org, man pages at https://man.vpsadminos.org, references at https://ref.vpsadminos.org and ISOs at https://iso.vpsadminos.org (README).
- Who runs it: vpsFree.cz, a Czech non-profit association. Contributors (`contributors`, CONFIRMED):
  - `aither64` (Jakub Skokan, company "@vpsfreecz"): 4618 commits
  - `snajpa` (Pavel Snajdr, "vpsFree.cz"): 723
  - `github-actions[bot]`: 223
  - `sorki`: 212
  - `cleverca22` (the not-os author): 42
  - 10 others with fewer
  - Of the last 100 `staging` commits, 80 are by Jakub Skokan and 20 by the bot. It is effectively one core developer, with an org behind him.
- Why, in their words (https://vpsadminos.org/):
  > "vpsAdminOS is an operating system that serves as a host for container virtualization. It is based on NixOS and not-os."
  > "vpsAdminOS was designed for purposes of vpsFree.cz, a non-profit association that provides virtual servers to its members. We were using OpenVZ Legacy since 2009, but needed to upgrade to a newer kernel, as modern Linux distributions stopped supporting the OpenVZ Legacy kernel."
  > The README says: "It is designed to run full distributions inside unprivileged containers which look and feel as much as a virtual machine as possible." and "vpsAdminOS is developed and used in production by vpsFree.cz". The production claim is SELF-REPORTED, though the public `vpsfree-cz-configuration` repo is cited as an example.

## 2. Architecture

- Kernel: "LTS kernel with a mix of out-of-tree patches to improve container experience" from https://github.com/vpsfreecz/linux (README). The latest commits update the "stable kernel to 6.12.121" and add many kernel livepatch commits (`commits?sha=staging`, CONFIRMED).
- Init: runit, with runlevels `single`, `rescue` and `default`. You can switch with `svctl switch <runlevel>` or `runsvchdir`, or boot into one with the kernel argument `runlevel=<name>` (https://vpsadminos.org/os/runlevels/).
- Storage and containers: ZFS, LXC, the Ruby tools `osctl`/`osctld` and BIRD for routing (README).
- How it relates to the NixOS module system (CONFIRMED from source):
  - It has its own module list. `os/modules/nixos-modules.nix` imports **57 selected NixOS modules** from nixpkgs: etc, activation-script, users-groups, pam, sudo, sudo-rs, wrappers, firewall, nftables, sshd, nix-daemon, nix.nix, nix-flakes, kernel, sysctl, lxc, lxcfs, apparmor, console, locale and others.
  - The rest come from `os/modules/` (services, osctl, system/boot/runit, tasks and others).
  - `os/modules/nixos-compat.nix` stubs NixOS options that imported modules reference. Examples: `boot.initrd.systemd.enable` is read-only `false`, and `services.displayManager` and `services.firewalld.enable` are stubbed.
- Pattern: NixOS module **options** are kept, and the **implementation** is rewritten as runit services. For example, `os/modules/services/networking/sshd.nix` reads `config.services.openssh` and defines `runit.services.sshd = { run = ... exec sshd -D -f /etc/ssh/sshd_config }`. The only network services shipped are `bird`, `chronyd`, `firewall-iptables`, `lxcbr-dnsmasq`, `nftables`, `rpcbind` and `sshd`.
- Boot and activation: it is meant to run from RAM via netboot. Installation to disk is optional: "Although vpsAdminOS is meant to be run from memory, it is also possible to install it on a hard drive" (https://vpsadminos.org/os/installation/). It uses a GRUB bootloader for disk installs.
- Missing compared with NixOS: almost all of the ~2000 NixOS service modules, since only 57 nixpkgs modules are imported. There is no systemd, and it is not a desktop OS. "vpsAdminOS is a custom spin of NixOS and as such is not supported by NixOS deployment tools like NixOps or morph" (https://vpsadminos.org/os/deployment/).

## 3. Install / use (copied from their docs)

Try it in QEMU (README):
```bash
git clone https://github.com/vpsfreecz/vpsadminos/
cd vpsadminos
make        # Build the OS
make qemu   # Run under qemu
```
> "Our kernel live-patch facility requires ccache to build the OS." (README)

Install to disk (https://vpsadminos.org/os/installation/):
```
vpsadminos-generate-config --root /mnt --hostname my-node
vpsadminos-install --root /mnt --flake /mnt/etc/vpsadminos#my-node
vpsadminos-rebuild switch
vpsadminos-enter --root /mnt
```
Systems are flake outputs `vpsadminosConfigurations.<name>`, built via `vpsadminos.lib.vpsadminosSystem` (https://vpsadminos.org/os/deployment/).

Containers (README):
```bash
osctl pool install tank
osctl ct new --distribution alpine myct01
osctl ct netif new bridge --link lxcbr0 myct01 eth0
osctl ct start myct01
```

Binary cache (README):
```nix
nix.settings = {
  substituters = [ "https://cache.vpsadminos.org" ];
  trusted-public-keys = [ "cache.vpsadminos.org:wpIJlNZQIhS+0gFf1U3MC9sLZdLW3sh5qakOWGDoDrE=" ];
  fallback = true;
  connect-timeout = 15;
};
```

NixOS guests inside vpsAdminOS containers (https://vpsadminos.org/containers/nixos/):
```nix
nixosConfigurations.vps = nixpkgs.lib.nixosSystem {
  system = "x86_64-linux";
  modules = [ vpsadminos.nixosModules.containerStable ./configuration.nix ];
};
```
The release map for guest modules covers 22.11 through 26.05. `containerUnstable` is for unstable guests.

## 4. Compatibility

- nixpkgs for the host OS: `flake.nix` sets `inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05"`. The root `nixpkgs` is locked to `nixpkgs_2` = nixos-26.05 rev `3c1b4aef12b6...`. There are also `nixpkgsContainerStable` = nixos-26.11 (used for container templates) and `nixpkgsUnstable` (`flake.lock`, CONFIRMED). `.version` reads `26.05`. A bot bumps nixpkgs daily ("flake: nixpkgs 64ac961a0 -> 3c1b4aef1", 2026-12-07). Porting to a new NixOS release is a manual process described in `PORTING.md`.
- Nix implementation: the README says "Nix >= 2.4 or `experimental-features = nix-command flakes`". It imports NixOS's `services/system/nix-daemon.nix`. No alternative implementation is mentioned.
- Carry-over from a NixOS host config: low. Only the 57 imported modules' options apply, and only where vpsAdminOS has rewritten the implementation as runit (CONFIRMED from `nixos-modules.nix` and the `os/modules/services` tree). It is designed to host containers, and full NixOS systems run **inside** them via `nixosModules.containerStable`. That guest path is where NixOS configs carry over in full.
- CI evidence (MEASURED): `.github/workflows/ci.yml` runs on `self-hosted` runners. It builds the toplevel closure into the binary cache, runs several `nix build .#checks.x86_64-linux.*` checks and then a VM test suite (`./test-runner.sh`). The last 10 `ci.yml` runs on `staging` (2026-12-03 to 2026-12-07) were 5 success and 5 failure (`actions/workflows/ci.yml/runs?branch=staging`). The 3 most recent are all success. There are 3837 workflow runs in total. Other workflows: rspec, rubocop, kernels, livepatch, livepatch-qualification, kernel-retention, daily-update and flake-update. "Weekly kernel retention" failed on 2026-12-07.

## 5. Features, limitations, known issues, maintenance

- Features (SELF-REPORTED unless noted):
  - unprivileged LXC system containers with user namespaces, cgroup limits, ZFS datasets, send/receive migration and declarative containers (docs nav at https://vpsadminos.org);
  - kernel livepatching (heavy recent commit activity, CONFIRMED);
  - an OOM daemon (`osctl-oomd` dir) and an RTNL watchdog;
  - runit runlevels;
  - NixOS guest modules for 22.11 to 26.05.
- Limitations: not supported by NixOps or morph without patches. vpsFree uses its own `confctl` deployment tool (deployment docs). The build requires ccache and compiles the kernel and ZFS ("For the first time, the build can take a long time", setup docs). It is host-only and has no desktop.
- Open issues: 9, all issues, with 0 open PRs (`issues?state=open`, CONFIRMED). Examples:
  - #93 "Failed teardown hooks during pool import leave a stale host veth claim" (2026-11-22)
  - #92 "osctld restart during a container reboot can leave the container stopped" (2026-11-22)
  - #90 "Livepatch 6.12.95 v6: stalled transition leaves nf_tables unregistered" (2026-09-14)
  - #52 "systemd BPF firewall warnings" (2021)
- Maintenance: very active. The last push was 2026-12-07T22:35Z, with daily commits. GitHub releases are not used. Tags are `vpsAdminOS-release-23.06-*`, and the newer process is in the docs "Release process" page (not fetched). The repo has an `AGENTS.md` (contributor and agent guidelines) and a `skills/` dir, which suggests AI-assisted development. ASSUMED from the filenames; I did not read `skills/`.

## 6. License

MIT. The GitHub API says `MIT`. `LICENSE.txt` is headed "Copyright (c) 2018 vpsFree.cz, z.s." (CONFIRMED).

## 7. When to pick it / when not

- **Pick it** to run a dedicated container host (a VPS hosting node or homelab hypervisor) that runs many unprivileged full-distro LXC containers on ZFS, netbooted from RAM, with a declarative Nix host config. NixOS guests are first-class. It is the only project in this group with an org behind it, real production use (self-reported), CI with VM tests and a binary cache.
- **Don't pick it** as a general NixOS replacement or desktop:
  - only 57 NixOS modules are imported, and services are re-implemented as runit by hand;
  - most of a NixOS host config will not evaluate or will not do anything;
  - standard NixOS deploy tools do not work;
  - it ships a custom patched kernel.
- For a systemd desktop, it is irrelevant except as a hypervisor-style box idea.

## Gaps

- The production scale at vpsFree.cz (node count) was not found. I did not read `vpsfree-cz-configuration`.
- CI failure causes for the 5 failing staging runs were not examined (logs not downloaded by rule).
- I did not verify whether `vpsadminos-generate-config`/`vpsadminos-install` are in CI tests. The branch name `2026-06-06-os-install-tests` hints at it, but this is ASSUMED.
- I did not count the `os/modules` own-module total. I did not read the full runit module (`os/modules/system/boot/runit/default.nix`).
- I did not fetch the ISO availability at https://iso.vpsadminos.org.
