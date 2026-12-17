+++
name = "nix-alt-manix-manic-systems"
description = "Manix (Manic Systems) -- cppnix-fork (downstream), last commit 2026-12-07: \"a downstream distribution of Nix… customizations and additional features built for our specific needs at Manic Systems\" (README)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "cppnix-fork-downstream"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Manix (Manic Systems)

class: cppnix-fork (downstream) | report status: active | runnable CLI: yes (builds as nix) | in nixpkgs: no (nixpkgs `manix` is an unrelated doc searcher)

live repo status, read 2026-12-08T04:00:30Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T00:30:59Z", "last_commit": "2026-12-07T00:30:48Z", "default_branch": "master", "stars": 3, "fork_of": "NixOS/nix", "license": "LGPL-2.1"}`

## discovery report entry

- **URL:** https://github.com/manic-systems/manix (GitHub fork of NixOS/nix)
- **Language / license:** C++, LGPL-2.1.
- **Status:** active. Last commit 2026-12-07 'add "nix system" command' (GH API).
- **What:** "a downstream distribution of Nix… customizations and additional features built for our specific needs at Manic Systems" (README).
- **nixpkgs:** nixpkgs `manix` is the unrelated nix-community doc searcher.

## regrounded against the source (overrides the reports below where they disagree)

- 2026-12-08 TESTED: the `default` package at 5cc4538 FAILS to build: its own functional test `nix-functional-tests:gc-transient` failed (228 ok, 12 skipped, 1 fail). Built the `nix-cli` attr instead (reports nix (Manix) 2.37.0pre20261207_5cc4538) and dumped it.
- Delta vs upstream 2.36.0 from the dumps: settings add `reject-flake-config`, `transient-store-size`, `veneer-cache-dir`, `veneer-cache-size`, `veneer-helper`; commands add `nix system {activate,apply,boot,build}`; builtins and xp list identical; no shared default changed.
- CONTRADICTS the deep dive: with `--option experimental-features nix-command`, evaluating a `__contentAddressed` derivation is refused ("experimental Nix feature ca-derivations is disabled") exactly as on upstream 2.36.0, and the `experimental-features` default is the same as upstream. So ca-derivations is NOT hard-enabled in the binary; where the deep dive saw that (a module or config?) was not checked.

## deep dive (06-manix.md, subagent report, URL per claim)

# #6 Manix (manic-systems/manix)

Researched 2026-12-07. Every claim has a URL or `gh api` path fetched this session. Not to be confused with nixpkgs
`manix`, which is the nix-community doc searcher (`pkgs/by-name/ma/manix/package.nix`, `homepage =
"https://github.com/nix-community/manix"`).

## 1. What it is, who runs it, why

- **Repo:** https://github.com/manic-systems/manix. It is a GitHub fork of NixOS/nix, created 2026-11-30
  (`gh api repos/manic-systems/manix` returns `"fork": true, "parent": "NixOS/nix", "created_at": "2026-11-30T16:20:00Z"`).
  - Description: "Downstream distribution of Nix, customized for our needs".
  - Issues are **disabled** (`"has_issues": false`).
  - 3 stars.
- **Why**, from the README (`gh api repos/manic-systems/manix/readme`):
  > "Manix is a downstream distribution of Nix. It includes customizations and additional features built for our specific
  > needs at Manic Systems."

  The rest of the README is the unmodified upstream Nix README. There is no other rationale, roadmap or user docs.
- **Who.** The org is manic.systems (https://manic.systems, org created 2026-05-24, description "Controlled failure.").
  - Public members: `amaanq`, `faukah`, `max-privatevoid`, `NotAShelf` (`gh api orgs/manic-systems/public_members`).
  - The site lists people: amaanq, atagen, faukah, max-privatevoid, NotAShelf, outfoxxed, pieter0101, WillLillis.
  - The site's "Software index" lists 21 projects (dix, circus, cade, ncro, tack, evix, rom, nixtopsy, npr, nixploit, ...)
    but **does not list Manix**.
- **Key fact: the Manix patch-set commits are authored by `max-privatevoid`** (`(email omitted)`), the Nix Super
  maintainer (#3). Example: `gh api repos/manic-systems/manix/commits/146a48569b`, `.author.login`.
- Upstream contributor Amaan Qureshi (`amaanq`, `(email omitted)`) authored 97 of the 114 ahead commits.

## 2. Architecture: patch set vs CppNix

- **Comparison:** `gh api repos/NixOS/nix/compare/NixOS:master...manic-systems:manix:master` returns
  `status=diverged ahead=114 behind=73`. The merge base is `a639a46482` (2026-11-30), "daemon: Make --stdio mode more
  robust against accident fd inheritance (#16934)".
- **Version:** `.version` = `2.37.0`, i.e. upstream master (unreleased) as of 2026-11-30.
- **Authors of the ahead commits:** Amaan Qureshi 97, Max 13, Jörg Thalheim 3, atagen 1. 147 files changed; 61 under
  `src/libstore`, 30 under `tests/functional`.
- **It is a rebased patch stack, force-pushed.** `gh api repos/manic-systems/manix/activity` shows repeated `force_push` on
  `refs/heads/master` by `max-privatevoid`:
  - 2026-11-30 (several)
  - 2026-12-01T01:00:20Z
  - 2026-12-07T00:30:59Z (`492dd9af8b->5cc4538ab1`)

  Commit SHAs are **not stable**. Pin by hash at your own risk of the ref disappearing.
- **Structure:** empty marker commits divide the stack:
  - `8fea1b3a3e` "----- special project -----"
  - `6f195c60f4` "----- misc features -----"
  - `f7cee0326f` "----- manix patchset -----"

### Section A: manix branding (Max)

| Commit | What |
|---|---|
| `42bc8bfe1a` "use cade" | adds `.cade` (`load flake .#native-clangStdenv`). cade is manic.systems' env manager |
| `2876ac54d9` "init manix README" | README preamble |
| `ed1f41769c` "manix branding" | `src/libmain/shared.cc` L350: `fmt("%1% (Manix) %2%", ...)`, plus `src/libcmd/repl.cc`, `packaging/everything.nix`, a repl test |

### Section B: "special project" (mostly Amaan Qureshi): libstore/build engine

These are large, unreleased libstore changes. Upstream search for `hiddenInputs`, `veneer`, `"transient paths"` and
`__trees` in NixOS/nix issues/PRs returns **0** results each (`gh api search/issues`). So they are **not** upstream PRs.
The commits carry Gerrit-style `Change-Id:` trailers. Three Jörg Thalheim commits **are** open upstream PRs carried early:

- NixOS/nix#16476 / #16477 "libstore: replace the build trace of a deleted output on rebuild"
- #16459 "resolveDerivedPath: rebuild dynamic derivations lost to GC"
- #16465 "libstore: build floating CA outputs under the same scratch path every time"

All open per `gh api search/issues`.

Themes, with representative commits (titles from the compare API):

- **New derivation attributes / store features:**
  - `54577b7962` "libstore: add the `hiddenInputs` derivation attribute". Release note `doc/manual/rl-next/hidden-inputs.md`:
    > "lists inputs whose closures are realised and may be referenced by the outputs, but are not made available inside
    > the sandbox"

    The motivation in the commit is bind mounts exceeding `fs.mount-max`.
  - `4838ed6bf3` (`__trees`), `4bd2f12495` (`__writableTrees`), `167bf7143a` "mount manifests as veneers through one
    __veneers list".
  - `d1be8e7e3e` documents `veneers`, `writableVeneers` and `transient` in `derivation-options-v1.yaml`. `transient` is
    "a cache the store evicts under `transient-store-size` rather than keeps for its roots".
  - `690e82f4c7` "keep transient paths under a size budget"; `fbfd0439b6` "evict transient paths to 90% of their budget".
  - `9668ba576f` "let a builder add store paths from its files".
- **Concurrency rework:**
  - "off the worker thread" series: `22ffcf7e39`, `1299011225`, `1ef7f8cc23`, `737501475c`, `bea8ca02ed`, `c0de01662b`,
    `0822403706`, `944eeb7d7e`.
  - `cb341208e5` "run goal work on threads that never exit".
  - `1b999e72dc` "bound the helper thread pool".
  - `00cd0e4b2e` "start the Linux sandbox from a helper program, not a fork".
- **CA / dynamic derivations / build traces:** about 20 commits, e.g.:
  - `442eaaf169` "ask the daemon for the outputs of a floating CA derivation"
  - `f39dc8ff2b` "substitute a floating CA derivation through its inputs' build traces"
  - `d1f68b111e` "accept an unsigned realisation the store already records"
- **Misc:**
  - `36f8b047b2` "libexpr: parse TOML 1.1 in fromTOML". This is an **evaluation-visible** change vs upstream.
  - `8a1a3da0bf` / `c04eec4b26` mimalloc tuning.
  - `f66adf291c` "nix-daemon: give workers the service cgroup as the build cgroup root".
  - `28f1ef6e61` "libfetchers: defer finding a git remote's default branch to the fetch".
  - `37ea1cae4e` "drop the ZFS shm workaround".

### Section C: "misc features" (Max): re-ports of Nix Super features

| Commit | What | Source evidence |
|---|---|---|
| `146a48569b` "libutil: enable some experimental features by default" | `ExperimentalFeatureSettings::isEnabled` returns `true` unconditionally for **`Flakes`, `NixCommand`, `FetchTree`, `Cgroups`, `AutoAllocateUids`, `CaDerivations`, `DynamicDerivations`**. It deletes `tests/functional/experimental-features.sh` assertions (-34) and several unit-test cases | patch from `gh api repos/manic-systems/manix/commits/146a48569b` |
| `364f1c5365` "libflake: implement reject-flake-config" | same `reject-flake-config` setting as Nix Super | `src/libflake/include/nix/flake/settings.hh` L41-48 |
| `b60d856c0f` "libcmd: add default flake handling" | an attr-path-shaped installable becomes `"flake:default#" + prefix` (registry entry named `default`, the Nix Super variant, not nix-dram's `default-flake` setting). Regex `[a-zA-Z0-9_"-][a-zA-Z0-9_".,^\*-]*` | patch to `src/libcmd/installables.cc` |
| `41a207f088` "flake: memoize harder" | `flake.nix` +15/-15 (packaging only) | |
| `d771be1459` "libstore: also use busybox for the ssh shenanigans" | same `external-helper-shell` meson option as Nix Super | |
| `267955f36b` "libcmd: add activatables" | `src/libcmd/activatables.cc`, `activatables.hh` | |
| `5cc4538ab1` "add \"nix system\" command" | `src/nix/system.cc` (+196): `nix system build/activate/apply/boot`, privilege escalation via `doas` then `sudo` | `src/nix/system.cc` L15-16, L93-171 |

### Nix Super features NOT in Manix (checked on current master)

- No `src/nix/home.cc`, so no `nix home` (raw fetch failed).
- No `call-package`, `override-attrs` or `apply-to-installable` in `src/libcmd/installables.cc` (0 matches).
- No `IN_NIX3_SHELL` in `src/nix/env.cc` (0 matches).
- No `__super` constant in `src/libexpr/primops.cc`.
- `forceTrivialValue` is upstream's (`if (value.isThunk() && value.isTrivial())`), so **flake inputs must still be
  trivial**.

## 3. Install / use

- **Documented install: none.** The README has no install section. The flake `description` is unchanged upstream ("The
  purely functional package manager", `flake.nix` L2). There is no `nixConfig` and no published binary cache (no
  `substituters` in `flake.nix`).
- The only inferable route is building the flake, e.g. `github:manic-systems/manix`. Which outputs to use is not
  documented. **Not found:** any NixOS module, nixpkgs attr or release tag.
- Commands available beyond stock Nix: `nix system build|activate|apply|boot` (`src/nix/system.cc`).
  - `apply` = `switch-to-configuration switch` and sets the profile.
  - `boot` = `CmdSystemBoot`.
  - `activate` = `switch-to-configuration test` (or `dry-activate` with `--dry-run`).
  - Default attr: `nixosConfigurations.<hostname>`.

## 4. Compatibility

- **Self-reported:** nothing. There is no compatibility statement anywhere in the repo README.
- **Evidenced / derived from source:**
  - CA derivations and dynamic derivations are **always on**, and `experimental-features` cannot disable them. Upstream
    treats both as experimental. Anything that behaves differently under `ca-derivations` behaves differently here, for
    example `__contentAddressed` derivations being accepted.
  - New derivation attributes (`hiddenInputs`, `__trees`/`__veneers`, `transient`) are only understood by a Manix daemon.
    A derivation using them on stock Nix would either be ignored or rejected. ASSUMED, not tested.
  - `fromTOML` parses TOML 1.1, so evaluation can differ from CppNix/Lix on TOML input. Source: commit title only.
  - Bare attr-path installables resolve via the `default` registry entry, the same incompatibility class as Nix Super.
- **CI evidence: none.** `gh api repos/manic-systems/manix/actions/runs` returns `total_count 0`, and the head commit has
  0 check runs. Tests were edited to match the forced features (commit `146a48569b`).

## 5. Features, limitations, issues, maintenance

- **Maintenance:** very active but very young. The repo is a week old; the last force-push was 2026-12-07T00:30:59Z. Its
  base is 73 commits behind upstream master as of today.
- **Issues:** issue tracker disabled. 0 open PRs (`open_issues_count 0`). No public bug channel on GitHub; the site links
  a Matrix room.
- **Limitations:**
  - Undocumented; "for our specific needs".
  - History rewritten on every rebase.
  - No cache, no CI.
  - A large unreviewed libstore delta (97 commits) with no upstream PRs for the headline features.

## 6. License

LGPL-2.1: `gh api repos/manic-systems/manix` returns `license.spdx_id=LGPL-2.1`, inherited from Nix.

## 7. When to pick it / when not

- **Pick it if** you specifically want one of these and can build Nix yourself:
  - the Manic Systems store work (`hiddenInputs`, veneers, transient store paths, the threaded build engine);
  - always-on CA plus dynamic derivations on an up-to-date upstream master base;
  - Nix Super-style `nix system` with a current base.

  It is effectively the successor of Nix Super's `nix system`/default-flake bits on a fresh base, by the same author.
- **Don't pick it if** you need any of:
  - stable refs (force-pushed)
  - docs
  - CI evidence
  - a cache
  - an issue tracker
  - Nix Super's `nix home` / CLI override features
  - eval parity with stock Nix (TOML 1.1, forced CA)

  Treat it as an org-internal distribution that happens to be public.

## Gaps

- **Matrix room / any announcement of Manix:** not found. Tried manic.systems (not listed) and the repo README.
- **Whether the special-project features are submitted to upstream under other titles:** only exact-phrase searches were
  run (`hiddenInputs`, `veneer`, `transient paths`, `__trees`, plus two titles). A broader search was not done.
- **The `transient-store-size` setting text:** not read in source. Only the schema doc mentions it.
- **Flake output names for installing:** not read (no `nix flake show` allowed). I did not read the full `flake.nix`.
