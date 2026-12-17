+++
name = "nix-alt-nami"
description = "nami -- frontend, last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "frontend"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nami

class: frontend | report status: active (alpha) | runnable CLI: yes (`nami`) | in nixpkgs: no

live repo status, read 2026-12-08T04:01:36Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T20:45:57Z", "last_commit": "2026-12-07T20:45:55Z", "default_branch": "main", "stars": 69, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/shiolabs/nami, https://namios.dev/blog/nixpkgs-without-evaluating
- Rust, MIT, alpha. Last commit 2026-12-07 "nami 0.25.1" (GH API).
- Installs nixpkgs packages "byte for byte, without running Nix's evaluator on your computer". The evaluation is done once per release and shipped as a signed catalog. Config is YAML. It uses cache.nixos.org and `/nix/store`, and goes through Nix's store if Nix is installed. x86_64-linux only (blog).

## deep dive (93-nami.md, subagent report, URL per claim)

# 93. nami (Shio Labs) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output, CI run or file seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `071d4768` "nami 0.25.1" (2026-12-07), `gh api repos/shiolabs/nami/commits`.

## 1. What it is, who runs it, why

- Repo description: "The easy declarative package manager for Linux and macOS: list the apps you want in one file, and
  nami installs them on any distro." (`gh api repos/shiolabs/nami`). Homepage https://namios.dev.
- README: "nami is a declarative package manager for Linux and macOS. You list the apps you want in one plain file, your
  user.nami.yaml, and nami makes your computer match it. It's YAML, so there's no new language to learn."
  (https://github.com/shiolabs/nami/blob/main/README.md)
- README on Nix: "the packages are nixpkgs': over 140,000 ... You don't install or learn Nix, and your setup is YAML, not
  the Nix language." And: "nami is its own program, in Rust, and doesn't run Nix to install anything. nixpkgs is
  evaluated once per release, ahead of time, into a signed catalog, so `nami install ripgrep` is a lookup."
- Why, blog (https://namios.dev/blog/nixpkgs-without-evaluating, "November 26, 2026 · Shio Labs"): it "installs those
  same packages, byte for byte, without running Nix's evaluator on your computer" and "Doing it once is the whole trick."
- Who: Shio Labs (https://shiolabs.dev). The `shiolabs` GitHub org was created 2026-11-24 and has 3 public repos
  (`gh api orgs/shiolabs`). Contributors API lists only `shiolabs[bot] 32` (`gh api repos/shiolabs/nami/contributors`);
  every commit's author name is "Shio Labs". No human maintainer is named in the repo. **MEASURED.**
- History is not the real history: repo created 2026-11-25, "Initial commit" 2026-11-30, already at 0.22.10; the
  CHANGELOG starts at 0.19.0 dated 2026-11-25 (`gh api repos/shiolabs/nami/contents/CHANGELOG.md`). So development
  happened elsewhere and was imported. 32 commits in the public repo, 2026-11-30 to 2026-12-07. **MEASURED.**
- AI disclosure: no Co-Authored-By / Claude / Codex / Copilot strings in any of the 32 commit messages (checked). Not
  found either way.
- Roadmap: "Coming soon: namiOS ... A declarative Linux distribution, built on nami" (README). SELF-REPORTED.

## 2. Architecture

From https://github.com/shiolabs/nami/blob/main/ARCHITECTURE.md (SELF-REPORTED design doc, consistent with the file
tree):

- **Replaces the Nix evaluator and the Nix client for install-time.** One Rust binary. "It never runs Nix's evaluator to
  install something." It uses nixpkgs' outputs, cache.nixos.org and `/nix/store`.
- **Catalog**: `index/build-index.sh <release-url> <out-dir>` is "the one place where Nix evaluates nixpkgs", using
  nix-eval-jobs in a throwaway `nixos/nix` container. Output: `index-<system>.json(.xz)`, `drvs/`, `defs/`, `icons.tar`,
  `versions/`, signed ed25519 over the file's sha256. Built on GitHub runners by `.github/workflows/catalog.yml` twice a
  day "each day nixpkgs has a newer release than the live catalog", uploaded to "namios.dev's R2 bucket".
  **MEASURED** (workflow file read).
- **Channel**: default `https://namios.dev/menu/nixos-unstable`, which names a release folder. Fetched this session: it
  returned `c555305170f8`; `index-x86_64-linux.json.sig` and `index-aarch64-linux.json.sig` exist there (HTTP 200);
  `index-aarch64-darwin` / `index-x86_64-darwin` return 404 at that path. **MEASURED.** Where the Mac catalogs live: not
  found (the guide says Intel Macs use nixpkgs 26.05, so probably another channel; ASSUMED).
- **Version history**: `index/history.py` adds "every earlier version of each package, from nixos-unstable releases
  since 2016 and stable channels from 16.03 on", sharded into 4096 signed `versions/<shard>.json`. `- firefox: 150`
  picks "the newest build whose version is 150 or starts with `150.`".
- **Store**: packages in `/nix/store` (fixed). nami's own state in `/nami` (or `/nix/var/nami` on macOS). Without Nix,
  nami keeps its **own path registry** (`/nami/db/<hash>-<name>.json`), not Nix's SQLite db; it verifies narinfo
  signatures and NAR hashes itself. **With Nix installed** (`Nix::detect` looks for `/nix/var/nix/db/db.sqlite` and a
  `nix-store`), "the store is Nix's": downloads go through `nix-store --realise`, builds via `nix-store --import`, and
  each path gets a GC root under `/nix/var/nix/gcroots/`. `NAMI_NIX=off` disables this.
- **Daemon**: its own root `nami daemon` on `/nami/daemon.sock`, JSON protocol, `SO_PEERCRED`, polkit action
  `org.namios.change-computer`. Installed as `nami-daemon.service` or OpenRC/runit equivalents. Not the nix-daemon.
- **Profiles/generations**: `/nami/profiles/default` (system), `/nami/profiles/per-user/<login>/default`, plus a
  `runtime` graphics profile that links nixpkgs' mesa at `/run/opengl-driver` "as on NixOS".
- **Activation**: dotfiles are symlinked from a per-generation store path; services are **systemd units** (system and
  `systemctl --user`) copied, not linked, into place; `/etc` files only from `system.nami.yaml`. On macOS, services are
  launchd jobs (macos.yml comment). No NixOS module system: config is YAML "with a fixed set of keys" (blog).
- **Builds**: "recipes" (`package.nami.yaml`) run nixpkgs' own `stdenv/setup` builder with variables written from YAML,
  in a bubblewrap sandbox. Output paths are "a hash of the whole job", not Nix derivation hashes. Unfree packages and
  Hydra-uncached ones are built locally from catalog build definitions.
- **Other**: `nami bundle` (single-file app with its own runtime, rewrites `/nix/store` to a same-length `/tmp/<prefix>`),
  Flathub apps, Homebrew casks on macOS without Homebrew, `nami mcp` (MCP server for agents), `nami import` (home-manager,
  `shell.nix`, flake, `configuration.nix` -> YAML, uses Nix in a separate store).

## 3. Install / use

From the README (SELF-REPORTED):

```sh
curl -fsSL https://namios.dev/install | sh          # add -s -- --no-app to skip the GUI
nami search ripgrep
nami install ripgrep
nami list
nami undo
nami apply              # make this computer match your user.nami.yaml
nami history
```

Files: `~/.config/nami/user.nami.yaml` (user), `/etc/nami/system.nami.yaml` (`sudo nami apply`), `project.nami.yaml` +
`nami.lock` (`nami shell`, `nami run`, `nami up`). Example from README:

```yaml
packages:
  - ripgrep
  - nodejs: 22
  - git:
      ~/.gitconfig:
        user:
          name: Ada
aliases:
  ll: eza -l --git
env:
  EDITOR: hx
```

On NixOS (docs/guide/install.md): "The same one-line installer, or import the release's `nixos/nami.nix` and run `sudo
nixos-rebuild switch`." Not in nixpkgs: `pkgs/by-name/na/nami/package.nix` on nixpkgs master is 404 (curl). **MEASURED.**

Uninstall: `sudo nami self-uninstall` or `curl -fsSL https://namios.dev/uninstall | sh` (README).

## 4. Compatibility

- **Nix implementations**: nami does not need any. Coexistence with an installed Nix is covered by `tests/nix.sh`, which
  copies Nix from the `nixos/nix:latest` image (CppNix) into Ubuntu 24.04, once with a writable and once with a
  read-only store "as NixOS mounts it". **That script is not run by any CI workflow** (rg over all 7 workflow files found
  only `tests/arm/e2e.sh` and `tests/mac/e2e.sh`). Lix and Determinate: not mentioned in the README, guide or blog; not
  tested. `Nix::detect` keys on `/nix/var/nix/db/db.sqlite` + `nix-store`, which Lix and Determinate also have (ASSUMED,
  not verified). Benchmark compares against "Nix 2.35.6" (README). **MEASURED** for what CI runs; the rest UNKNOWN.
- **nixpkgs channel**: the default catalog follows `nixos-unstable`; Intel Macs get "nixpkgs 26.05, the last release that
  builds for Intel Macs" (install guide). You cannot pin an arbitrary nixpkgs commit; you get whatever catalog Shio Labs
  signed (the lock pins a catalog channel+release, and the newest six catalogs are kept locally).
- **Platforms** (README/guide, SELF-REPORTED): Linux x86_64 and aarch64; macOS 14+ Apple silicon and Intel. "nami is
  tested on Ubuntu, Debian, Fedora, Arch, openSUSE, Alpine and Void". The blog (2026-11-26) said "x86_64 Linux only ...
  for now"; the aarch64-linux catalog now exists (MEASURED above), so the shallow discovery entry is stale.
- **What CI actually demonstrates** (MEASURED from `.github/workflows/*.yml` and `gh api repos/shiolabs/nami/actions/runs`):
  - `ci.yml` on every push/PR: `cargo test --release`, the static build, GUI build+tests, script parse checks, all on
    `ubuntu-24.04`. Success on 071d4768.
  - `arm-linux.yml` and `macos.yml`: real installer e2e on `ubuntu-24.04-arm`, `macos-15`, `macos-15-intel`, but
    `workflow_dispatch` only (run by hand for releases). ARM Linux succeeded on 071d4768; **macOS failed twice on
    071d4768 (0.25.1)** at 2026-12-07T20:46 and 21:26.
  - The multi-distro claim rests on `tests/distros.sh` and other `tests/*.sh` container suites that CONTRIBUTING says
    you run locally; none run in CI. So "tested on 7 distros" is SELF-REPORTED.
- **Breaks**: read-only roots. Issue #1 (Fedora COSMIC Atomic 45, composefs read-only `/`) was fixed in 0.23.0 via
  ostree `root.transient-ro` (https://github.com/shiolabs/nami/issues/1, reporter confirmed on 0.24.0). Services need
  systemd; "On Alpine or Void, apps and files work" (README). Bundles are glibc-only. Asahi 16K pages untested (guide).

## 5. Features, limitations, maintenance

- Features (README): YAML config, per-change `nami undo`, version picking by major (`nodejs: 22`), offline instant search
  (memory-mapped local index), per-project toolchains with a lockfile, services, dotfiles, secrets (`!secret`),
  `nami sync`, Flathub, Homebrew casks on macOS, `nami bundle`, GUI app, MCP server.
- Performance claim: search 11 ms vs 1.3 s, new machine with three tools 4.3 s vs 8.4 s, 33 MB vs 114 MB installed,
  "Measured November 19, 2026: nami 0.18.7 and Nix 2.35.6". SELF-REPORTED; `tests/bench/nami-vs-nix.sh` exists, not run.
- Limitations in their words: "What Nix's overlays and overrides can express, nami mostly can't." "A fix that lands in
  nixpkgs reaches nami with the next catalog." "You trust the catalog's signer for what a name means." (blog). README
  "Not there yet": macOS gets ready-built packages only, no `services:`/`settings:`/Flathub/bundles; no Windows.
- Issue #2 (2026-12-06) asks for nixpkgs/home-manager module support -- i.e. NixOS/HM modules are not usable
  (https://github.com/shiolabs/nami/issues/2).
- Trust model: the built-in catalog key signs catalogs from GitHub runners (`packaging/catalog-keys`); nami fetches the
  newest release+catalog daily (`nami-update.timer`, `updates: manual` disables). Release self-update is signed with a
  separate key set (ARCHITECTURE.md §9).
- Maintenance (MEASURED): 69 stars, 2 forks, 2 open issues, 0 PRs ever, 32 commits in 8 days, releases 0.19.0 ->
  0.25.1 in 13 days (CHANGELOG). Self-described "alpha". GitHub Releases list is empty (`gh api .../releases`); releases
  are served from namios.dev.

## 6. License

MIT (`gh api repos/shiolabs/nami` -> `MIT`; README "MIT licence ... packages keep their own licences").

## 7. When to pick it / when not

Pick it when: you want nixpkgs binaries on a non-NixOS Linux or Mac for people who will never write Nix, with undo and
per-project toolchains, and you accept a single vendor's signed catalog as the source of truth.

Do not pick it when: you need overlays, overrides, NixOS/home-manager modules, arbitrary nixpkgs pins, or a Nix
implementation choice; when you need a multi-maintainer project with real history (one bot account, 13 days of public
releases); or when "tested on" must mean CI-tested (only Ubuntu unit tests run per-push; distro and Nix-coexistence
suites are local scripts). For a NixOS user it adds a second package manager, second daemon and second registry on top of
the same `/nix/store`.

## Gaps

- Mac catalog location: not found (404 at the unstable release path for both darwin systems).
- Whether nami next to Lix or Determinate works: not tested by the project, not verifiable read-only. UNKNOWN.
- Who is behind Shio Labs: no person named in repo, org profile or README. Not found.
- Pre-0.22.10 history: not public. Not found.
- Did not read `install.sh` or the daemon source; the architecture section is the project's own document.
