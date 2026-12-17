+++
name = "nix-alt-fp-feel-co"
description = "fp (feel-co) -- pkgset-fork, last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "pkgset-fork"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# fp (feel-co)

class: pkgset-fork | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:02:06Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T02:32:08Z", "last_commit": "2026-12-07T02:32:02Z", "default_branch": "feel-unstable", "stars": 7, "fork_of": "NixOS/nixpkgs", "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/feel-co/fp (branch `feel-unstable`). "nixpkgs, but make it emotional." Last commit 2026-12-07 "steam: remove nm" (GH API). The purpose is unclear beyond the tagline.

## deep dive (130-fp-feel-co.md, subagent report, URL per claim)

# 130. fp (feel-co) -- project summary

Researched 2026-12-08 from the GitHub API and public pages only. Labels: **SHOWN** (the repository, its CI or the compare
API shows it) and **STATED** (only the project's own text says it). The project has almost no docs, so most of this file
is **SHOWN**.

Repo: https://github.com/feel-co/fp (GitHub fork of NixOS/nixpkgs, default branch `feel-unstable`). Org:
https://github.com/feel-co .

## 1. Overview

- Repo description: "nixpkgs, but make it emotional." (`gh api repos/feel-co/fp`). **STATED**. That tagline is the only
  self-description found.
- The README on `feel-unstable` is the unchanged upstream nixpkgs README (`gh api repos/feel-co/fp/readme?ref=feel-unstable`).
  **SHOWN**
- Org description: "When in doubt, turn 'puter off and go out". The org's blog link https://feel-co.org serves a default
  "Welcome to nginx!" page (`gh api orgs/feel-co`, curl 2026-12-08). **SHOWN**
- Sibling repos in the org include hjem, smfh, ndg, nixdoc, alejandra ("The sometimes-compromising Nix Code Formatter
  with feelings") and netflix ("Not Entirely Tenable Fork of Lix") (`gh api orgs/feel-co/repos`). **SHOWN**
- Goals: not found. A web search for "feel-co/fp" returned nothing about the project.

## 2. Design

- **Model: a patch stack rebased onto `nixos-unstable`.** `compare/nixos-unstable...feel-co:fp:feel-unstable` on
  2026-12-08: status `ahead`, 23 ahead, 0 behind, 27 files. The merge base is upstream `nixos-unstable`'s head
  (2026-12-01T01:18), and the fork's own `nixos-unstable` branch is `identical` to upstream's
  (`gh api repos/NixOS/nixpkgs/compare/...`). **SHOWN**
- **The 23 commits** (compare API, all **SHOWN**):
  - Package additions: `vscode-generator-code`, `python3Packages.musicxml`, `python3Packages.verysimpletree`, `homr`,
    `netf-lix` (a package for the org's Lix fork), `evercal`, `chd`.
  - Behaviour changes to upstream packages: `steam: remove nm`, `alt-tab-macos: patch out pro` (adds
    `0003-enable-pro-features.patch`), `spotify: (darwin) 1.2.98.301 -> 1.3.12.2781`, `appimageTools: drop tls from curl`,
    `fetch-nupkg/build-dotnet: remove sourceProvenance (!)`, `waydroid: remove duplicate, broken d-bus service`,
    `keepassxc: allow declarative config`, `webcord: disable writing to config`, `flatpak: fix fontconfig path remap`,
    `nix-output-monitor: use custom symbols`.
  - NixOS module changes: `nixos: maximise mmap ASLR entropy on x86_64 and AArch64` (authored by edef, +22 lines in
    `nixos/modules/config/sysctl.nix`), `nixos/zsh: use absolute path to hostname binary`, `nixos/nix: conf warnings are
    fine, only check for errors`.
  - `stage: remove aliases from nixpkgs`: comments out `aliases` in `pkgs/top-level/stage.nix`, so alias attribute names
    are gone from the package set (diff read via `gh api repos/feel-co/fp/commits/<sha>`).
  - CI: `ci: automated rebases on nixos-unstable`, `ci: fix?`.
- **Who.** 21 of 23 commits are authored by éclairevoyant; others by NotAShelf (CI), edef (ASLR) and Nicothekiller
  (flatpak). The committer on all branch-head commits is éclairevoyant (commits API). **SHOWN**
- **Sync with upstream.** A `Daily Rebase` workflow (`.github/workflows/daily-rebase.yml`, 336 lines, added in PR #2 by
  NotAShelf, "Somewhat sloppy, but probably does work.") is meant to rebase onto `upstream/nixos-unstable` daily at 00:00
  UTC, build changed packages with `nix-build` and open a PR into `feel-unstable`
  (https://github.com/feel-co/fp/blob/feel-unstable/.github/workflows/daily-rebase.yml,
  https://github.com/feel-co/fp/pull/2). **SHOWN**
- **That workflow has never succeeded.** 293 runs since 2026-08-31, 0 with conclusion `success`; the latest run fails at
  the "Checkout repository" step of "Check for upstream updates"
  (`gh api repos/feel-co/fp/actions/workflows/<id>/runs`, `.../runs/<id>/jobs`). **SHOWN**. The branch is still rebased:
  head commits carry committer times 2026-12-01 (7), 2026-12-03 (20) and 2026-12-07 (3)
  (`gh api repos/feel-co/fp/commits?sha=feel-unstable`), which points to manual rebases. The manual part is ASSUMED.
- **Other branches.** `master` (a stale upstream copy, 4,086 behind), `nixos-unstable` (upstream mirror), and topic
  branches `infrecless-systemd` (2025-11-12), `init-rhai-etc` (2026-04-27), `netflix-testing` (2026-05-07), `no-alias`
  (2025-11-12), `signal-staging-next` (2026-07-18) (`gh api repos/feel-co/fp/branches`, commits API). **SHOWN**
- Patch policy, release cadence, binary cache: not found.

## 3. Getting started

- No usage instructions exist. Not found.
- By GitHub flake-ref convention the branch is reachable as `github:feel-co/fp/feel-unstable` (it is also the default
  branch, so `github:feel-co/fp`). This is inferred from the branch name and default branch (**SHOWN**), not from any doc.
- Channel, substituter and key: not found.

## 4. Compatibility

- Tracks upstream `nixos-unstable` only (daily-rebase.yml; compare base). No stable-release branch exists (branch list).
  **SHOWN**
- How close: 0 commits behind upstream `nixos-unstable` on 2026-12-08, plus 23 commits on top (compare API). **SHOWN**.
  Upstream `nixos-unstable` itself was 1,496 commits behind `nixpkgs-unstable` at that moment, so fp is as fresh as the
  NixOS channel and no fresher (`compare/nixpkgs-unstable...feel-co:fp:feel-unstable`: 1,496 behind). **SHOWN**
- Not a drop-in for upstream: removing `aliases` breaks any expression that uses an alias attribute name. This follows
  from the `stage.nix` diff (**SHOWN**). How many configs it breaks was not measured.
- The `fetch-nupkg/build-dotnet: remove sourceProvenance` and `alt-tab-macos: patch out pro` commits change package
  metadata and features away from upstream (compare API). **SHOWN**

## 5. Status

- Latest commit on `feel-unstable`: 2026-12-07T02:32:02Z, "steam: remove nm". `pushed_at` 2026-12-07T02:32:08Z
  (`gh api repos/feel-co/fp/commits?sha=feel-unstable`, `gh api repos/feel-co/fp`). **SHOWN**
- Issues are disabled (`has_issues: false`). Open PRs: 0. Closed PRs: 2 (#1 "lixPackageSets.lix_2_92: default to
  nixpkgs from registry in default-flake patch", #2 the rebase CI) (GitHub search API, 2026-12-08). **SHOWN**
- Contributors: the contributors API returns 403 ("too large") for this fork. The fork-only commits come from 4 authors:
  éclairevoyant, NotAShelf, edef, Nicothekiller (compare API). **SHOWN**
- Stars: 7. Repo created 2025-02-02 (`gh api repos/feel-co/fp`). **SHOWN**
- CI: the only fork-specific workflow fails on every run (section 2). The other runs are upstream workflows, which show
  `skipped` (`gh api repos/feel-co/fp/actions/runs`). **SHOWN**
- Documented limitations: none written. Not found.

## 6. License

- MIT (`gh api repos/feel-co/fp`, `license.spdx_id`). **SHOWN**

## 7. Fit

- The project's docs say nothing about intended users or use cases. Not found.
- Inferred from what is shown: it reads as a personal or small-group nixpkgs carrying its authors' own packages and
  preferences on top of `nixos-unstable`. With no docs, no cache, no issue tracker, a rebase CI that has never
  succeeded, and alias removal, it does not fit as a general upstream replacement. Inference from **SHOWN** facts.

## Gaps

- Purpose and intended audience beyond the tagline: not found.
- Who runs the rebases now and how often: inferred from commit timestamps only.
- Binary cache: not found.
- Why the Daily Rebase checkout fails: the job uses `token: ${{ env.GITHUB_TOKEN }}`, which is not set in the job env as
  read. That this causes the failure is ASSUMED; the run log was not downloaded.
- The topic branches (`infrecless-systemd`, `no-alias`, `netflix-testing`, etc.) were not diffed.
