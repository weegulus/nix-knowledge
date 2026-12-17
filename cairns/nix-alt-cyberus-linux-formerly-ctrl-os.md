+++
name = "nix-alt-cyberus-linux-formerly-ctrl-os"
description = "Cyberus Linux (formerly CTRL-OS) -- pkgset-fork (LTS downstream), last commit 2026-12-07: \"a commercially supported downstream distribution of NixOS focused on Embedded Devices… We will support 26.05 until May 2031\". \"drop in replacement\" n"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "pkgset-fork-lts-downstream"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Cyberus Linux (formerly CTRL-OS)

class: pkgset-fork (LTS downstream) | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:55Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T21:39:13Z", "last_commit": "2026-12-07T21:38:58Z", "default_branch": "cyberus-linux-26.05", "stars": 10, "fork_of": "NixOS/nixpkgs", "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/Cyberus-Linux/nixpkgs ("Cyberus Linux LTS Branches of Nixpkgs/NixOS"), https://github.com/Cyberus-Linux/Cyberus-Linux, docs https://docs.cyberus-linux.com/ (docs.ctrl-os.com 301-redirects there)
- **Status:** nixpkgs fork last commit 2026-12-07 (GH API).
- **What:** "a commercially supported downstream distribution of NixOS focused on Embedded Devices… We will support 26.05 until May 2031". "drop in replacement" nixpkgs input (docs). Backer: Cyberus Technology GmbH.

## deep dive (120-cyberus-linux.md, subagent report, URL per claim)

# 120. Cyberus Linux (formerly CTRL-OS) -- project summary

Researched 2026-12-08 from public pages and the GitHub API only. Labels: **SHOWN** (the repository, its API, the
compare API or a live HTTP response shows it) and **STATED** (only the project's docs or website say it).

Repos: https://github.com/Cyberus-Linux/nixpkgs (GitHub fork of NixOS/nixpkgs, default branch `cyberus-linux-26.05`),
https://github.com/Cyberus-Linux/Cyberus-Linux (issue tracker), https://github.com/Cyberus-Linux/cyberus-linux-modules.
Docs: https://docs.cyberus-linux.com/ .

## 1. Overview

- "Cyberus Linux is a commercially supported downstream distribution of NixOS focused on Embedded Devices."
  (https://docs.cyberus-linux.com/) **STATED**
- "On top of key NixOS features, reproducibility and the declarative module system, Cyberus Linux offers long-term
  support for 5 years and is ready for the Cyber Resilience Act (CRA)." (https://docs.cyberus-linux.com/) **STATED**
- "We will support 26.05 until May 2031." (https://docs.cyberus-linux.com/) **STATED**
- "We are a manufacturer in terms of the CRA, taking over CVE monitoring obligations and providing assistance with
  compliance documentation." (https://docs.cyberus-linux.com/) **STATED**
- The vendor page says "We offer at least 5 years of support for the NixOS 26.05", "Choose from the release-small or an
  extended set of packages", and lists "Expert Support (9x5)". It publishes no prices.
  (https://www.cyberus-technology.de/cyberus-linux, which https://cyberus-linux.com/ 301-redirects to) **STATED**
- Backer: Cyberus Technology GmbH. The fork's branding module sets `vendorName = "Cyberus Technology GmbH"`
  (`cyberus-linux/modules/branding.nix` on `cyberus-linux-26.05`,
  https://github.com/Cyberus-Linux/nixpkgs/blob/cyberus-linux-26.05/cyberus-linux/modules/branding.nix). **SHOWN**
- Former name CTRL-OS. The rename commit is "cyberus-linux: renaming" (2026-08-28). The old `ctrlos-26.05` branch's
  last commit "treewide: add tombstone" (2026-09-11) replaces `lib/default.nix` with `builtins.abort` and the message
  "The ctrlos-26.05 branch will not be updated anymore."
  (`gh api repos/Cyberus-Linux/nixpkgs/commits?sha=ctrlos-26.05`) **SHOWN**
- Repo description: "Cyberus Linux LTS Branches of Nixpkgs/NixOS" (`gh api repos/Cyberus-Linux/nixpkgs`). **SHOWN**

## 2. Design

- **What the fork changes.** `compare/release-26.05...Cyberus-Linux:cyberus-linux-26.05` on 2026-12-08 gave 370 commits
  ahead and 20 behind, status `diverged`. 276 of the 370 are merge commits. The net diff is 74 files and 2,712 changed
  lines (`gh api repos/NixOS/nixpkgs/compare/release-26.05...Cyberus-Linux:cyberus-linux-26.05`). **SHOWN**
- **Content of the diff.** Mostly security and point-release bumps that are not yet in upstream `release-26.05`: glibc
  ("2.42-103 -> 2.42-113; fixes CVE-..."), openssl, openssh, systemd, zlib (`cve-2026-85091.patch`), gnutls, expat,
  python3.11 to 3.14 point releases, go_1_26, imagemagick, ghostscript, cups, libxslt, unzip CVE patches, gstreamer and
  others. Plus a `cyberus-linux/modules/` directory (branding, default) and edits to `lib/trivial.nix` and
  `nixos/modules/module-list.nix` (same compare, `.files[]`). **SHOWN**
- **Is it upstream content?** The branch is also ahead of upstream `staging-next-26.05` (359 ahead) and `staging-26.05`
  (246 ahead), so it is not just an early copy of upstream's staging branches
  (`gh api repos/NixOS/nixpkgs/compare/staging-next-26.05...Cyberus-Linux:cyberus-linux-26.05`). Many fork-only commits
  have upstream authors (Robert Schütz, R. Ryantm, Martin Weinelt) with Cyberus staff as committer, which fits
  cherry-picks. That reading is ASSUMED. **SHOWN** (the counts)
- **Branding.** `branding.nix` sets `distroName = "Cyberus Linux"`, `distroId = "cyberus-linux"`, a default channel of
  `https://channels.cyberus-linux.com/channel/cyberus-linux-${release}.tar.xz`, and adds the substituter
  `https://cache.cyberus-linux.com/` and key `ctrl-os:baPzGxj33zp/P+GAIJXsr8ss9Law+qEEFViX1+flbv8=` to `nix.settings`,
  all at `lib.mkOverride 1400` (file linked in section 1). **SHOWN**
- **Sync with upstream.** 34 commits titled "Merge upstream branches release-26.05 into cyberus-linux-26.05", at least
  one per day from 2026-11-03 to 2026-12-07. Each is followed by "Merge branch
  'scheduled/release-updates-cyberus-linux-26.05'" from committer "Colibri" (183 such merges in the compare window)
  (compare API commit list). **SHOWN**
- **Where development happens.** Merge messages read "See merge request cyberus/ctrl-os/nixpkgs!379" and "Merge
  remote-tracking branch 'internal-gitlab/cyberus-linux-26.05'", so review happens on a non-public GitLab and GitHub is a
  publishing mirror (compare API commit messages). **SHOWN** (messages); that the GitLab is private is ASSUMED, as no
  public URL was found.
- **Patch policy.** No written patch or backport policy found in the docs or the repo. Not found.
- **Release cadence.** One LTS release (26.05) is published. The downloads page lists only "Cyberus Linux 26.05"
  (https://docs.cyberus-linux.com/downloads/). **STATED**. Branches present: `cyberus-linux-26.05`, `ctrlos-26.05`
  (tombstoned), `ctrlos-24.05` (last commit 2026-07-02), `ctrlos-unstable` (last commit 2026-05-15)
  (`gh api repos/Cyberus-Linux/nixpkgs/branches`). **SHOWN**
- **Binary cache.** `https://cache.cyberus-linux.com/nix-cache-info` returns 307 to
  `https://ctrl-os-binary-store.s3.fr-par.scw.cloud/nix-cache-info`, which serves `StoreDir: /nix/store` (curl,
  2026-12-08). **SHOWN**. The vendor page says "Our binaries are served from an exclusive and fast cache, independent of
  upstream." (https://www.cyberus-technology.de/cyberus-linux) **STATED**
- **Channel.** `https://channels.cyberus-linux.com/channel/cyberus-linux-26.05.tar.xz` returns 307 to
  `/permanent/ctrlos-e6633d42dc6a28f18cc569720c23a89fdd06da49.tar.xz`, and that commit is identical to the
  `cyberus-linux-26.05` head on 2026-12-08 (`gh api .../compare/e6633d4...cyberus-linux-26.05`, `identical`). **SHOWN**
- **CI.** The GitHub Actions runs on the fork are upstream nixpkgs workflows and show `skipped`
  (`gh api repos/Cyberus-Linux/nixpkgs/actions/runs`). No public build or test CI for Cyberus Linux was found. **SHOWN**
  (the skips); the Cyberus CI itself: not found.

## 3. Getting started

All from https://docs.cyberus-linux.com/first-steps/ . **STATED**

- Flake input: `inputs.nixpkgs.url = "https://channels.cyberus-linux.com/channel/cyberus-linux-26.05.tar.xz";`
- Optional cache in `nixConfig`: `extra-substituters = [ "https://cache.cyberus-linux.com" ];`,
  `extra-trusted-public-keys = [ "ctrl-os:baPzGxj33zp/P+GAIJXsr8ss9Law+qEEFViX1+flbv8=" ];`
- Channel: `sudo nix-channel --add https://channels.cyberus-linux.com/channel/cyberus-linux-26.05.tar.xz nixos`, then
  `sudo nix-channel --update`. "The channel name is still nixos".
- npins: `npins add tarball --name nixpkgs https://channels.cyberus-linux.com/channel/cyberus-linux-26.05.tar.xz`.
- Other pinning tools: swap `https://channels.nixos.org/nixos-26.05/nixexprs.tar.xz` for the Cyberus tarball.
- It can be used for packages on non-NixOS distros: "LTS Nix-Based Packages on Ubuntu / Red Hat / SUSE Linux".
- Extra modules: `cyberus-linux-modules.url = "github:cyberus-linux/cyberus-linux-modules";` plus its overlay
  (https://docs.cyberus-linux.com/modules/). **STATED**
- The docs push the channel over the GitHub branch: the tombstone text says "Instead of pulling Cyberus Linux from
  GitHub, please consider using our channel to get the latest tested and pre-built version." (tombstone commit, section
  1). **SHOWN**

## 4. Compatibility

- Tracks upstream `release-26.05` only, with merges at least daily in November and December 2026 (section 2). **SHOWN**
- On 2026-12-08 it was 20 commits behind `release-26.05`, and the merge base was dated 2026-12-07T20:17
  (compare API). **SHOWN**
- "If you're using NixOS 26.05, it is a drop in replacement." (https://docs.cyberus-linux.com/) **STATED**
- Option and attribute differences from upstream: the diff touches package versions and the branding module only. No
  removed attributes were seen in the 74-file list (compare API `.files`). **SHOWN**. A full check of eval equivalence was
  not done.
- No unstable track is maintained now. `ctrlos-unstable` is 135,470 commits behind `nixos-unstable` with no commits
  since 2026-05-15 (`compare/nixos-unstable...Cyberus-Linux:ctrlos-unstable`). **SHOWN**
- 24.05: `ctrlos-24.05` is "ahead" of `release-24.05` by 809 commits (behind 0), with last commit 2026-07-02. The docs and
  vendor page do not mention 24.05 (compare API; https://www.cyberus-technology.de/cyberus-linux). **SHOWN**

## 5. Status

- Latest commit on `cyberus-linux-26.05`: 2026-12-07T21:38:58Z, "Merge branch
  'scheduled/release-updates-cyberus-linux-26.05'" (`gh api repos/Cyberus-Linux/nixpkgs/commits?sha=cyberus-linux-26.05`).
  **SHOWN**
- Issues are disabled on the nixpkgs fork (`has_issues: false`). Open PRs: 0. Bugs go to
  https://github.com/cyberus-linux/cyberus-linux (https://docs.cyberus-linux.com/support/), which has 0 open issues,
  0 closed issues and 1 closed PR (GitHub search API, 2026-12-08). **SHOWN**
- Contributors: the GitHub contributors list of a fork counts all of upstream, so it is not used. Among the fork-only
  commits, the people committing or merging are Julian Stecklina, whoomee, whispers, Noi0103, Conrad Bandt, Samuel
  Dionne-Riel and Martin Messer, plus the "Colibri" merge account and `github-actions[bot]` (compare API). **SHOWN**
- Stars: 10 (nixpkgs fork), 19 (Cyberus-Linux repo) (`gh api repos/...`). **SHOWN**
- Documented limitations: the installation media are "Soon!" for both x86_64 and aarch64
  (https://docs.cyberus-linux.com/downloads/). **STATED**. Roadmap items not yet shipped: machine-readable vulnerability
  reports and a Secure Boot module (2026-Q4), delta updates (2027-Q1), TPM-backed disk encryption and A/B boot
  (2027-Q2) (https://docs.cyberus-linux.com/). **STATED**
- Support is 9x5, not 24x7, and no SLA figures are published (https://www.cyberus-technology.de/cyberus-linux).
  **STATED**
- Open issues worth knowing: none public.

## 6. License

- nixpkgs fork: MIT (`license.spdx_id`, `gh api repos/Cyberus-Linux/nixpkgs`). **SHOWN**
- Cyberus-Linux repo and cyberus-linux-modules: Apache-2.0 (`gh api repos/Cyberus-Linux/Cyberus-Linux`,
  `gh api repos/Cyberus-Linux/cyberus-linux-modules`). **SHOWN**
- Commercial support terms: not found.

## 7. Fit

- Suits, per its docs: product teams on NixOS 26.05 who need a 5-year support window and CRA work (CVE monitoring, SBOMs
  via `nix-sbom-helper`), especially embedded devices: "Are you evaluating Nix or NixOS for your product? Are you worried
  about CRA obligations for manufacturers? Does NixOS' fast upgrade cycle keep you up at night?"
  (https://docs.cyberus-linux.com/, https://docs.cyberus-linux.com/guides/sbom-generation/). **STATED**
- The vendor page also targets VS-NfD (German government restricted) products and "EU sovereignty standards"
  (https://www.cyberus-technology.de/cyberus-linux). **STATED**
- Does not suit, inferred from what is published: anyone wanting unstable or a release other than 26.05 (no maintained
  branch, section 4), anyone needing install media today ("Soon!"), or anyone wanting to review or contribute in public,
  as review happens on a GitLab merge-request system that is not public (section 2). These are inferences from **SHOWN**
  facts, not statements in the docs.

## Gaps

- A written patch or backport policy (what gets in, and how fast after a CVE): not found.
- Public CI or Hydra-like build status for the channel: not found. The docs call the channel "tested and pre-built"
  (tombstone text), but no test results are public.
- What "release-small or an extended set of packages" means for the cache, and which attributes are built: not found.
- Pricing and SLA terms: not found.
- Status of `ctrlos-24.05` (still supported or abandoned): not found in the docs.
- The cache was checked only through `nix-cache-info`. No `.narinfo` for a specific path was fetched.
