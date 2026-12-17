+++
name = "nix-alt-nixithos"
description = "NixithOS -- nixos-alike, last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# NixithOS

class: nixos-alike | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:40Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T17:37:01Z", "last_commit": "2026-12-07T17:36:31Z", "default_branch": "main", "stars": 19, "fork_of": null, "license": "NOASSERTION"}`

## discovery report entry

- **URLs:** https://github.com/YoungEscapist/nixithos, https://youngescapist.github.io/nixithos/, Discourse "NixithOS: NixOS without systemd" (https://discourse.nixos.org/t/nixithos-nixos-without-systemd/81640, title via search API)
- Last commit 2026-12-07 "Release NixithOS 26.11 Zokor" (GH API).
- "choose s6, dinit, runit, OpenRC or Finit… This is not a rewritten distribution but a layer on top of ordinary nixpkgs… the same configuration.nix, the same options" (README).

## deep dive (99-nixithos.md, subagent report, URL per claim)

# 99. NixithOS

All facts were fetched on 2026-12-07/08 UTC through `gh api`, raw GitHub contents and the Discourse JSON API. Labels: **CONFIRMED** means I checked it this session against the API, the source tree or a CI record. **SELF-REPORTED** means only the project's own prose (README, docs/status.md, release notes) says it. **TESTS-IN-TREE** means a test file exists in the repo, but there is no public CI run of it to inspect.

## 1. What it is, who runs it, why

- Repo: https://github.com/YoungEscapist/nixithos. GitHub description: "NixithOS: NixOS without systemd, on s6-rc". Site: https://youngescapist.github.io/nixithos/ (`gh api repos/YoungEscapist/nixithos`).
- Created 2026-10-18 (repo `created_at`). The first commit is dated 2026-10-17 and titled "NixithOS: NixOS без systemd, на s6-rc". There are 95 commits in total (the `Link: ...page=95` header on `commits?per_page=1`).
- Who: one person. 94 of the 95 commits on the first page are by `Yarik <(email omitted)>`. The remaining one, the 26.11 release commit, is by `YoungEscapist`. That local email is not linked to the GitHub account, so `contributors` shows only "YoungEscapist 1". There is no org or company backer. Some commit messages and docs are in Russian (`docs/ru`, `README.ru.md`). CONFIRMED.
- Why, in their words (README, https://github.com/YoungEscapist/nixithos/blob/main/README.md):
  > "NixOS without systemd: choose s6, dinit, runit, OpenRC or Finit as the init system and service manager. Devices are managed by `eudev`, logs by `s6-log`. The default is `s6-linux-init` with `s6-rc`."
  > "This is not a rewritten distribution but a layer on top of ordinary nixpkgs (currently the `nixos-26.11` branch). The configuration is still a NixOS configuration: the same `configuration.nix`, the same options, the same service modules. What changes is what runs underneath them."
  > "In NixOS every daemon, mount point and boot step is described by a systemd unit; two thousand modules are written that way. Throwing them away would be silly, so here `systemd.services.*` stays the **data model**"
- Community: the only Discourse thread is https://discourse.nixos.org/t/nixithos-nixos-without-systemd/81640. It has 1 post (`/t/81640.json`, `posts_count: 1`) by a third party, `nik-nox`, dated 2026-12-04: "It's only a month old and uses LLM so skepticism is normal but so far it looks promising." I did not verify the LLM claim from the repo. A code search for "claude" hit only `pkgs/overlay.nix`, and the commit "Keep nixpkgs' claude-code where it is newer than the pinned one" shows that claude-code is packaged in the overlay. Neither proves how the code was written.

## 2. Architecture

- Kernel and base: the stock Linux kernel from nixpkgs (the 26.11 pin). There is no custom kernel.
- Init and service manager: selectable with `nixithos.init`. The values are `s6` (the default: s6-linux-init plus s6-rc), `dinit`, `runit`, `openrc` and `finit` (README). SELF-REPORTED for behaviour. The module dirs `modules/s6`, `modules/dinit`, `modules/runit`, `modules/openrc` and `modules/finit` exist. CONFIRMED.
- The core trick is a build-time unit compiler. NixOS modules still generate `systemd.services.*` units. The `unitc` compiler then turns that unit directory into an s6-rc database, dinit service files, runit/unit-rc descriptions, openrc-run scripts or Finit stanzas (README, "How it works"). Under s6 it compiles two databases: `compiled-boot` treats all ordering as dependencies, and `compiled` keeps only Requires/BindsTo. After boot it switches to `compiled` with `s6-rc-update` (README, "Two databases instead of one").
- How it relates to the NixOS module system: it reuses nixpkgs' `nixos/modules/module-list.nix` and sorts each upstream module into one of three groups (`modules/parts.nix`, CONFIRMED by reading the source):
  - `kept`: imported untouched. This is "the overwhelming majority".
  - `optionsOnly`: the declarations stay but the `config` half is dropped. This group includes `system/boot/systemd.nix`, `system/activation/top-level.nix`, `system/activation/switchable-system.nix`, `system/boot/stage-2.nix`, `services/hardware/udev.nix`, every `system/boot/systemd/*.nix` (journald, logind, nspawn, oomd, repart, sysusers, tmpfiles, user, initrd and others), `networkd.nix`, `resolved.nix` and `timesyncd.nix`.
  - `dropped`: removed entirely. This is `system/boot/stage-1.nix`, plus `luksroot.nix` and `tasks/encrypted-devices.nix` on 26.11 or later.
- Replacements (README table "What replaces what", SELF-REPORTED):
  - eudev replaces systemd-udevd.
  - s6-log, with `journalctl -u` reading its text dirs, replaces journald.
  - elogind replaces logind.
  - dbus-daemon replaces dbus-broker.
  - sd-tools handle tmpfiles and sysusers.
  - a custom `unit-sntp` replaces timesyncd.
  - `unit-sandbox` provides a mount namespace for `PrivateTmp=`/`ProtectSystem=`.
  - a per-user s6-svscan replaces `systemd --user`.
  - a custom `switch-to-configuration` runs on top of `s6-rc-update`.
  - `systemctl` is kept as a thin wrapper.
- systemd libraries in packages are controlled by `s6.systemdPackages` (README):
  - `"replace"` is the default. It takes cache binaries and swaps `libsystemd` for `libelogind` and `libudev` for eudev.
  - `"rebuild"` rebuilds without systemd: "hours of compiling for a desktop".
  - `"keep"` leaves systemd in.
  - Except under `keep`, "a system whose closure still contains systemd does not build". docs/status.md says this uses `forbiddenDependenciesRegexes`. SELF-REPORTED.
- Activation and boot: stage 1 is the old scripted NixOS initrd with eudev. "nixpkgs 26.11 has dropped the scripted initrd, which is what stage 1 is here". The 26.05 scripted halves are vendored in `modules/system/boot/scripted` (README).
- What NixOS features are missing (README "Does not work, because it *is* systemd" and docs/status.md "Known not to work"/"Not done", SELF-REPORTED):
  - Missing outright: systemd-networkd (`networking.useNetworkd` is forced off), resolved, machined, homed, nspawn (so `containers.*` and `boot.isContainer` are unchecked), oomd, repart, sysupdate, the structured journal, systemd-cryptsetup, systemd-based initrd, and `system.etc.overlay`.
  - Not done: `.automount` units; on-the-fly template instances (`systemctl start foo@new`); `PrivateUsers=`, `IPAddressDeny=`, `DeviceAllow=`, `SocketBind*=` and `RestrictFileSystems=`; no emergency shell when boot fails.
  - On 26.11 the scripted initrd cannot handle ZFS or bcachefs root, clevis, iSCSI or multipath roots, Plymouth, or network/SSH/OpenVPN in the initrd.
- Extra tooling: `nixith` replaces `nixos-rebuild` and the `nixos-*` tools, which "are no longer in `PATH`". Its subcommands are `switch`, `boot`, `test`, `build`, `build-vm`, `rollback`, `diff`, `why`, `services` and `switch --only <option path>` for partial rebuilds. There is also boot assessment with auto-rollback (`nixithos.bootAssessment`) and a Rust TUI installer (README).

## 3. Install / use (copied from their docs)

From the README:

```nix
{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";
  inputs.nixithos.url = "github:YoungEscapist/nixithos";
  inputs.nixithos.inputs.nixpkgs.follows = "nixpkgs";

  outputs = { nixpkgs, nixithos, ... }: {
    # the stock nixosSystem plus one module
    nixosConfigurations.box = nixpkgs.lib.nixosSystem {
      modules = [ nixithos.nixosModules.default ./configuration.nix ];
    };

    # or the same through the ready-made wrapper; `nixith --flake .#box2`
    # looks in nixithConfigurations first, then in nixosConfigurations
    nixithConfigurations.box2 = nixithos.lib.system {
      modules = [ ./configuration.nix ];
    };
  };
}
```

> "The nixpkgs revision has to be the one the module list was written for (`modules/parts.nix` checks this during evaluation and says exactly what moved)."

ISO and VM (README):
```console
$ nix-build -A iso                  # result/iso/nixithos-26.11-x86_64-linux.iso
$ nix-build -A configs.vm.vm        # the system in QEMU
$ ./result/bin/run-six-vm           # login: root / root
```
Manual install: `nixith generate-config --root /mnt` then `nixith install`. Switching the init system: set `nixithos.init = "dinit";` in `/etc/nixith/configuration.nix`, run `sudo nixith boot`, then reboot (README).

The flake exposes `lib.system`, `lib.muslSystem`, `nixosModules.default` (alias `nixosModules.s6`), `overlays.default`, `overlays.no-systemd` and packages for `x86_64-linux` and `aarch64-linux` (`flake.nix`, CONFIRMED). The release ISO is x86-64 only ("The x86-64 installer image", release notes for `26.11-20261207`).

## 4. Compatibility

- nixpkgs: `flake.nix` pins nixpkgs to rev `dd3cfcafd3168dacca0c76edcb40f60247041ade`. `lib/nixpkgs.json` has `"branch": "nixos-26.11"` at the same rev (CONFIRMED). The "unstable" option is a pinned `nixos-unstable` rev in `lib/nixpkgs-unstable.json` (README). Because the module list is tied to an exact nixpkgs revision, you cannot freely `follows` an arbitrary nixpkgs. `parts.nix` checks the list during evaluation (README, source comment in `flake.nix`).
- Nix implementation: not stated. It builds with plain `nix-build` and flakes. Which Nix runs on the installed system was not found. `upstream.without-nix` (`nix.enable = false`) is listed as working in docs/status.md.
- How much of a NixOS config carries over: the claim is "the same options, the same service modules". The evidence is SELF-REPORTED plus TESTS-IN-TREE:
  - docs/status.md says "1105 tests are available" via `nix-build -A upstream.<name>`, and lists about 24 named nixpkgs NixOS tests as passing: openssh, nginx, postfix, dovecot, samba, redis, bind, etcd and others.
  - Failing tests include `kea`, `fail2ban` and `systemd-confinement`.
  - There is no public pass/fail record for the other ~1080. **No CI runs any of these tests.** The repo's only workflow is `.github/workflows/pages.yml`, which deploys `site/` to GitHub Pages. Its 13 runs are all `pages` (CONFIRMED via `actions/runs`).
  - The 26.11 release notes say: "The release ISO booted to the installer in QEMU ... Full installation from the final ISO and physical hardware are outside this test run." That is self-reported manual testing.
- Anything in your config that uses `systemd.network.*`, `services.resolved`, `boot.initrd.systemd`, nspawn `containers.*`, `.automount` or the unapplied sandbox keys will not carry over. The build warns or forces options off (README, status.md).

## 5. Features, limitations, known issues, maintenance

- Notable features (SELF-REPORTED): five interchangeable init systems behind one `systemctl`/`journalctl` facade; `nixith diff` and `nixith why`; partial rebuilds with `switch --only`; boot assessment with rollback for systemd-boot, GRUB and Limine; a musl/BusyBox profile (`docs/musl-busybox.md`, commits from 2026-11-08 to 2026-11-10); LUKS2 and btrfs snapshots in the installer.
- Limitations (README, status.md): text logs with no structured journal fields; "Boot is slower than systemd where dozens of units start at once on one processor: each goes through the bash runtime"; `DynamicUser=` users persist; and the switch to 26.11 on s6 must be booted into because s6-rc 0.6 and 0.7 databases are incompatible.
- Issues: 2 total, both closed: #1 dinit as a second init, #2 openbox. There are 0 open issues or PRs (`issues?state=all`, CONFIRMED). With 19 stars and 0 forks, there is effectively no external user base.
- Activity: 10 releases from 2026-10-18 to 2026-12-07. The latest is `26.11-20261207`, "NixithOS 26.11 Zokor" (`gh api repos/.../releases`). Recent commits are on 2026-11-12 (Finit) and 2026-12-07 (release). The project is very new (about 7 weeks) and moves very fast with one author.

## 6. License

The GitHub API reports `NOASSERTION`. The `LICENSE` file is MIT text headed "Copyright (c) 2026 the nixos-s6 authors". It adds a notice that parts are derived from Nixpkgs/NixOS (stage-1.nix, stage-1-init.sh, stage-2-init.sh and others), "Copyright (c) 2003-2026 Eelco Dolstra and the Nixpkgs/NixOS contributors". The README says "MIT, like nixpkgs". CONFIRMED by reading `LICENSE`.

## 7. When to pick it / when not

- **Pick it** for an experiment that keeps an existing NixOS `configuration.nix` mostly intact while getting a non-systemd PID 1. It is the only project in this group that compiles the existing `systemd.services` definitions instead of asking you to rewrite services. It also suits trying different inits on one config.
- **Don't pick it** for anything you depend on:
  - it has one developer and is 7 weeks old;
  - there is no CI, and all test results are self-reported;
  - it is pinned to one exact nixpkgs revision;
  - it uses a scripted initrd that nixpkgs itself dropped in 26.11, with no ZFS or bcachefs root;
  - networkd, resolved, nspawn containers and the structured journal are gone;
  - a third party has flagged LLM authorship.
- For a systemd-based NixOS box, moving would mean losing any networkd, resolved or systemd-initrd usage, and each service would need verifying by hand.

## Gaps

- I did not run any test, so every "works" row in docs/status.md is unverified.
- Whether the code is LLM-written: only the third-party Discourse remark was found, nothing in the repo confirms it.
- Which Nix implementation the installed system uses: not found (I did not read `modules/base.nix` in full).
- The project site https://youngescapist.github.io/nixithos/ was not fetched. I used the README and docs instead.
- I did not count the exact number of `kept` upstream modules. The README says "two thousand", which is SELF-REPORTED.
