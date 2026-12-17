+++
name = "nix-alt-nuschtpkgs-nuschtos"
description = "nuschtpkgs (NuschtOS) -- pkgset-fork, last commit 2026-07-27"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "pkgset-fork"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nuschtpkgs (NuschtOS)

class: pkgset-fork | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:56Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T20:51:53Z", "last_commit": "2026-07-27T19:23:57Z", "default_branch": "main", "stars": 2, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/NuschtOS/nuschtpkgs. "as much a fork as a spoon", MIT.
- Default branch last commit 2026-07-27. Pushed 2026-12-07.
- "a Nixpkgs fork where we manually backport PRs… backports-26.05… rebased daily" (README).

## deep dive (122-nuschtpkgs.md, subagent report, URL per claim)

# 122. nuschtpkgs (NuschtOS) -- project summary

Researched 2026-12-08 from public pages, the GitHub API and the elbforge (Forgejo) API only. Labels: **SHOWN** (the
repository, its API or the compare API shows it) and **STATED** (only the project's README or docs say it).

Repos: https://github.com/NuschtOS/nuschtpkgs (GitHub mirror, not a GitHub "fork" object, so the cross-repo compare API
returns 404) and https://elbforge.org/NuschtOS/nuschtpkgs (listed first in the README).

## 1. Overview

- Repo description: "as much a fork as a spoon" (`gh api repos/NuschtOS/nuschtpkgs`). **SHOWN**
- "This is a Nixpkgs fork where we manually backport PRs that are *relevant to us*."
  (https://github.com/NuschtOS/nuschtpkgs/blob/main/README.md) **STATED**
- Why it exists, from the sister repo NuschtOS/nixos-modules: "Sometimes we use options from yet-to-be-merged Nixpkgs pull
  requests. ... To close that gap we offer a nixpkgs fork named nüschtpkgs. It contains the latest stable branch and
  unstable and it is daily rebased." (https://github.com/NuschtOS/nixos-modules/blob/main/README.md) **STATED**
- Who: the commits on the backport branches are committed by Sandro Jäckel (GitHub SuperSandro2000). The `main` branch
  (README only) has commits by Marcel (MarcelCoding) and Sandro (`gh api repos/NuschtOS/nuschtpkgs/commits?sha=main`,
  `gh api repos/NuschtOS/nuschtpkgs/contributors`). **SHOWN**
- An earlier README marked the backport branches "Not intended for outside use." That line is gone from the current README
  (diff of commit "ci: add backports-26.05", 2026-05-24, in
  `gh api repos/NuschtOS/nuschtpkgs/commits?sha=main`). **SHOWN**

## 2. Design

- **Model: a patch stack rebased onto upstream channel branches.** The `main` branch holds only `README.md` and
  `COPYING` (`gh api repos/NuschtOS/nuschtpkgs/git/trees/main`). Each `backports-XX.YY` branch is upstream's
  `nixos-XX.YY` channel branch plus a stack of commits on top. **SHOWN**
- The removed GitHub workflow `.github/workflows/rebase.yaml` ran `git rebase upstream/<channel>` and
  `git push --force-with-lease` on cron `15 14 * * *`, with the targets `nixos-unstable` <- `nixos-unstable`,
  `backports-25.11` <- `nixos-25.11` and `backports-26.05` <- `nixos-26.05` (diff of commit "actions: remove",
  2026-07-17, on `main`). **SHOWN**. After that commit, no workflow is in the GitHub repo, and where the rebase runs now
  was not found. The README still says "The currently active branches get automatically rebased daily onto upstream."
  (README) **STATED**
- **Evidence the rebase still happens.** Every commit at the top of `backports-26.05` has the same committer time,
  2026-12-07T02:44, with the original upstream authors kept (for example "mastodon: 4.7.6 -> 4.7.7" by Niklas Korz,
  "rust_1_99: init" by Marcel), which is what a rebase produces
  (`gh api repos/NuschtOS/nuschtpkgs/commits?sha=backports-26.05`). **SHOWN**
- **Size of the stack (2026-12-08).** Commits committed by Sandro Jäckel above the first upstream commit: `backports-26.05`
  257, `backports-26.11` 67, `nixos-unstable` 2. The base commits are identical to upstream's `nixos-26.05`,
  `nixos-26.11` and `nixos-unstable` heads (`gh api repos/NixOS/nixpkgs/compare/<base>...nixos-26.05` etc. return
  `identical`). **SHOWN**. The method assumes every backport carries him as committer, which held for the 100 commits
  read in full.
- **What the stack contains.** Version bumps and fixes for the services NuschtOS runs: mastodon, zammad and its NixOS
  module, hedgedoc, mediawiki, woodpecker, onlyoffice, jellyfin, librenms, hydra, rustfs, flare-signal,
  `nixos/phpfpm: apply fix for CVE-2026-115560`, `rust_1_99: init` and others (commit list above). **SHOWN**
- **Patch policy.** "manually backport PRs that are relevant to us" (README) **STATED**. Nothing more specific was found.
- **Release cadence.** Branches follow NixOS releases. The `main` history shows 24.11 dropped (2025-07-02), 25.05 dropped
  and 25.11 added (2026-02-10), 26.05 added (2026-05-24) (`gh api repos/NuschtOS/nuschtpkgs/commits?sha=main`). **SHOWN**
- **Binary cache.** None is mentioned in the README or the nixos-modules README. Not found. Since the base is a channel
  branch, base paths come from cache.nixos.org, and the backported packages would build locally. That last point is
  ASSUMED.

## 3. Getting started

From https://github.com/NuschtOS/nuschtpkgs/blob/main/README.md . **STATED**

- `nixpkgs.url = "git+https://elbforge.org/NuschtOS/nuschtpkgs.git?ref=backports-26.05&shallow=1";`
- or `nixpkgs.url = "github:NuschtOS/nuschtpkgs/backports-26.05";`
- "replace `backports-26.05` with your desired branch name".
- The nixos-modules README uses `nixpkgs.url = "github:NuschtOS/nuschtpkgs/nixos-unstable";`
  (https://github.com/NuschtOS/nixos-modules/blob/main/README.md). **STATED**
- Channel, substituter or key: not found.

## 4. Compatibility

- Branches (GitHub): `backports-24.05`, `backports-24.11`, `backports-25.05`, `backports-25.11`, `backports-26.05`,
  `backports-26.11`, `nixos-unstable`, `main` (`gh api repos/NuschtOS/nuschtpkgs/branches`). **SHOWN**. The README lists
  24.05 to 26.05 and does not list 26.11. **STATED**
- Last commit per branch: `backports-24.05` 2024-12-31, `backports-24.11` 2025-07-01, `backports-25.05` 2026-01-07,
  `backports-25.11` 2026-07-01, `backports-26.05` 2026-12-07, `backports-26.11` 2026-12-07, `nixos-unstable` 2026-12-04
  (`gh api repos/NuschtOS/nuschtpkgs/commits/<branch>`). **SHOWN**. So only 26.05, 26.11 and unstable are live.
- How close: the live branches sit on the current upstream channel head with zero lag on the base, and carry 257, 67 and
  2 extra commits (section 2). Upstream `release-26.05` was 102 commits ahead of `nixos-26.05`, which is normal channel
  lag and is not fork drift (`gh api repos/NixOS/nixpkgs/compare/3c1b4ae...release-26.05`). **SHOWN**
- Because the branches are force-pushed after each rebase, a locked rev can vanish from the branch history. Whether old
  revs stay fetchable by hash was not checked. ASSUMED risk.
- The GitHub and elbforge copies agree: `backports-26.05` head is `7da2a843a542...` on both
  (`curl https://elbforge.org/api/v1/repos/NuschtOS/nuschtpkgs/branches/backports-26.05`). **SHOWN**. elbforge also has a
  `nuschtos-nixos-unstable` branch not present on GitHub (elbforge branches API). **SHOWN**

## 5. Status

- Latest commit: `backports-26.11` 2026-12-07T20:50:58Z, "zammad: 7.2.3 -> 7.3.1". `pushed_at` 2026-12-07T20:51:53Z
  (`gh api repos/NuschtOS/nuschtpkgs`). **SHOWN**
- GitHub open issues: 0, open PRs: 0, closed issues: 2, closed PRs: 33 (GitHub search API, 2026-12-08). The closed items
  are branch-creation requests and dependabot/Renovate PRs for the old CI. **SHOWN**
- elbforge: `open_issues_count` 0, `open_pr_counter` 0 (https://elbforge.org/api/v1/repos/NuschtOS/nuschtpkgs). **SHOWN**
- Contributors (GitHub contributors API on `main`): MarcelCoding 7, SuperSandro2000 4. The backport branches are
  committed by one person (section 1). **SHOWN**
- Stars: 2. **SHOWN**
- Documented limitations: none written. Not found.

## 6. License

- MIT (`gh api repos/NuschtOS/nuschtpkgs`, `license.spdx_id`). **SHOWN**. The README repeats the nixpkgs note that "MIT
  license does not apply to the packages built by Nixpkgs". **STATED**

## 7. Fit

- Suits, per its docs: users of NuschtOS/nixos-modules who need options from nixpkgs PRs not merged yet, and anyone who
  wants NuschtOS's set of backports on top of a NixOS channel (README; nixos-modules README). **STATED**
- Does not suit, per its docs: the backports are chosen because they are "relevant to us", not by a public policy
  (README), and an earlier README said "Not intended for outside use" (section 1). **STATED**
- Inferred from what is shown: no binary cache was found, so the backported packages build locally, and branches are
  force-pushed daily. People who want a stable cached channel are better off on upstream. Inference from **SHOWN** facts.

## Gaps

- Where the daily rebase runs since GitHub Actions was removed on 2026-07-17: not found (no workflow on GitHub; the
  elbforge Actions API call failed).
- Binary cache, substituter or key: not found.
- A written selection policy for backports beyond "relevant to us": not found.
- Whether old rebased revs stay fetchable: not checked.
- The per-branch commit counts rely on the committer name. A full patch diff against upstream was not possible because
  the GitHub compare API cannot compare across non-fork repos.
