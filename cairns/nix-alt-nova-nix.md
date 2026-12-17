+++
name = "nix-alt-nova-nix"
description = "nova-nix -- reimpl, last commit 2026-12-07: \"evaluates Nix expressions, builds derivations into a Nix store and downloads from binary caches\". It runs natively on Windows with a from-source boot"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nova-nix

class: reimpl | report status: active | runnable CLI: yes (`nova-nix`) | in nixpkgs: `haskellPackages.nova-nix` 0.6.0.0, **meta.broken = true**

live repo status, read 2026-12-08T04:00:38Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T03:46:51Z", "last_commit": "2026-12-07T21:44:18Z", "default_branch": "main", "stars": 155, "fork_of": null, "license": "Apache-2.0"}`

## discovery report entry

- **URLs:** https://github.com/Novavero-AI/nova-nix, https://hackage.haskell.org/package/nova-nix
- **Language / license:** Haskell + C99, Apache-2.0.
- **Status:** active. Last commit 2026-12-07 "Release: 0.12.0.0" (GH API).
- **What:** "evaluates Nix expressions, builds derivations into a Nix store and downloads from binary caches". It runs natively on Windows with a from-source bootstrap (stage0-pe32, GNU Mes, TinyCC, GCC). It has its own commands (`nova-nix eval/build/profile`).
- **Compatibility:** "same drvPath" as upstream for every package on scoreboard trees. Downloads from cache.nixos.org.
- **Not yet supported:** flakes, nix-shell, Windows sandboxing (README Status).
- **nixpkgs:** `haskellPackages.nova-nix` 0.6.0.0 with `meta.broken = true`. Companion: https://github.com/Novavero-AI/nova-nix-spec (Lean models), https://github.com/Novavero-AI/install-nova-nix.

## deep dive (17-nova-nix.md, subagent report, URL per claim)

# 17. nova-nix -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** means a CI
run I read. **SELF-REPORTED** means the project's own prose. **DERIVED** means I counted it from the repo.
**ASSUMED** means my inference.

Pinned: `Novavero-AI/nova-nix`, branch `main`.

- Version: `nova-nix.cabal` says `version: 0.12.0.0`. The last commit is "Release: 0.12.0.0", 2026-12-07 (discovery
  report).
- Releases: the newest GitHub release is `v0.11.0.0`, published 2026-12-04 with 5 assets
  (`gh api repos/Novavero-AI/nova-nix/releases`). 0.12.0.0 is in the changelog and cabal file but had no GitHub release
  at research time.

## 1. What it is, who runs it, why

- "nova-nix is an implementation of Nix for Windows, macOS and Linux. It evaluates Nix expressions, builds derivations
  into a Nix store and downloads from binary caches." (README, `gh api repos/Novavero-AI/nova-nix/readme`).
- "Its commands are its own: `nova-nix eval` and `nova-nix build` take the place of `nix-instantiate --eval` and
  `nix-build`, and `nova-nix profile` that of `nix profile`."
- "nova-nix is experimental" (README).
- **Who:** "nova-nix is a project of Novavero AI Inc." (CONTRIBUTING.md). NOTICE: "Copyright 2026 Novavero AI Inc. and
  contributors".
  - Contributors (`gh api repos/Novavero-AI/nova-nix/contributors`): aoinoikaz 760, AniAthena 82, Pandapip1 12,
    puffnfresh 1, dependabot 1.
  - CONTRIBUTING says: "AI-assisted work is welcome; you are responsible for what you submit."
- **Why, in their words:** the architecture doc says "Upstream Nix is the specification for everything a user can
  observe". The difference is "a Haskell program whose evaluator keeps its values in C, and on Windows a native program
  with a toolchain bootstrapped from source" (`docs/architecture/README.md`). The README's pitch is "Native on Windows.
  It runs with no WSL or existing Nix installation".
- Created 2026-02-23. Repo stats: 155 stars, 3 forks (`gh api repos/Novavero-AI/nova-nix`).

## 2. Architecture

From `docs/architecture/README.md` and `docs/architecture/evaluator.md`.

**Languages:** Haskell 7.85 MB, C 0.73 MB, Nix 0.39 MB (`gh api .../languages`). GHC 9.14.1 (`tested-with`,
`nova-nix.cabal`).

**Parser:**

- "hand-written recursive descent over a lexer that reads the source as bytes".
- It interns names "in upstream's order", so attribute-set ordering matches CppNix.
- Three pure passes:
  - variable binding (upstream's `bindVars`)
  - closure trimming
  - path resolution
- An unbound variable fails before evaluation.

**Evaluator:**

- It compiles to bytecode: "16-byte instructions in C memory".
- "Everything evaluation makes lives in C: thunks, environments, attribute sets, lists, lambdas and strings. GHC's
  garbage collector never sees this graph".
- A region collector frees what each force allocated.
- Effects go through a `MonadEval` class, so tests run without a filesystem.

**Derivations:** `builtins.derivationStrict` renders `.drv` and computes store paths, "hashing exactly as C++ Nix does".

**Store:**

- "a directory of immutable paths and a SQLite database of the valid ones ... The database has upstream's tables, but
  it lives inside the store directory, in `.nova-nix/`".
- It refuses to add or remove paths in a store that upstream's database also manages.

**Substituter:**

- It verifies narinfo signatures and streams NARs.
- Formats come from the companion library nova-cache.
- "No cache is configured by default."

**Builder:**

- Linux: sandboxed via `nova-nix-sandbox`.
- macOS: optional `sandbox = true` profile.
- Windows: unsandboxed (README Status).

**Daemon:**

- `nova-nix daemon` "serves the store to other users' clients in upstream Nix's protocol, over a Unix socket ... or on
  Windows over the named pipe `\\.\pipe\nova-nix-daemon`" (README).
- The protocol module mirrors "upstream 2.35.4" serialisers. `minimumVersionNumber = VersionNumber 1 18`
  (`src/Nix/Daemon/Protocol.hs`).

**Windows bootstrap:** `pkgs/windows` builds the toolchain from stage0-pe32's seed: GNU Mes, TinyCC, then GCC 4.6.4, 10
and 16, then native x86_64 GCC (README). Building from the seed "takes hours" without a substituter.

**Companions:**

- `Novavero-AI/nova-nix-spec`, "Lean models of the Nix store layer, and a proof checker buildable from a seed", pushed
  2026-11-22.
- `Novavero-AI/install-nova-nix`, the installer and GitHub Action, Apache-2.0, pushed 2026-12-04.
- nova-cache.

**Experimental features** (`src/Nix/ExperimentalFeature.hs`):

- Names known include `flakes`, `nix-command`, `ca-derivations`, `pipe-operators` and others.
- Enabling an unimplemented one warns: "is enabled, but nova-nix does not implement it".
- **Pipe operators:** `|>` and `<|` do not appear in `src/Nix/Parser/Lexer.hs` or `src/Nix/Parser/Expr.hs` (rg, this
  session). ASSUMED: not implemented.

## 3. Install and use

Copied from the README.

**Windows (PowerShell):**

```powershell
irm https://raw.githubusercontent.com/Novavero-AI/install-nova-nix/v1/install.ps1 | iex
```

**macOS / Linux:**

```sh
curl --proto '=https' --tlsv1.2 -fsSL https://raw.githubusercontent.com/Novavero-AI/install-nova-nix/v1/install.sh | sh
```

**Release archives** (manual install; the README gives checksum steps with `SHA256SUMS`):

- `nova-nix-windows-x64.zip`
- `nova-nix-macos-arm64.tar.gz`
- `nova-nix-linux-x64.tar.gz`

**Platform requirements:**

- Windows: x64, and Windows 11 on Arm under emulation.
- macOS: "macOS 26 or newer on Apple silicon".
- Linux: "glibc 2.38 or newer, and the GMP and zlib libraries".

**GitHub Actions:** `- uses: Novavero-AI/install-nova-nix@v1`.

**Basic use:**

```console
$ nova-nix eval --expr '1 + 2'
$ nova-nix eval --strict --expr '{ a = 1 + 1; }'
$ nova-nix build ./nixpkgs -A hello --substituter https://cache.nixos.org --trusted-key cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY=
```

- Store: `/nix/store` on Linux and macOS, `C:\nix\store` on Windows. `--store DIR` overrides. Do not share a store with
  upstream Nix: "in a store upstream Nix also manages, `nova-nix store gc` would delete upstream's paths".
- Windows needs Developer Mode for symlinks.
- Windows cache: `substituters = https://cache.novavero.ai` with
  `trusted-public-keys = cache.novavero.ai-1:9gQ7tLWMM+2tdC9H5sKMJltDIPfD7X2GWlZe8Aa8hHQ=` (README).
- CLI reference: https://novavero.ai/docs/nova-nix/cli (HTTP 200).

**Package managers:**

- **nixpkgs:** `haskellPackages.nova-nix` is version `0.6.0.0` with `broken = true`
  (`hackage-packages.nix` on nixpkgs master). `configuration-hackage2nix/broken.yaml` line 4343:
  `nova-nix # failure in job https://hydra.nixos.org/build/322986559 at 2026-03-11`.
- **Hackage:** versions up to 0.11.0.0 (https://hackage.haskell.org/package/nova-nix/preferred).

**From source:** `git clone https://github.com/Novavero-AI/nova-nix.git && cd nova-nix && cabal update && cabal build && cabal test`.

## 4. Compatibility with CppNix

### nixpkgs evaluation, MEASURED

The Scoreboard workflow run `47282740530` (workflow_dispatch on `main`, head `915b9cc7d9`, 2026-12-04) walks every
attribute `nix-env -qa` visits for x86_64-linux. It compares drvPaths with upstream `nix-instantiate`. Read from the job
logs (`gh api --allow-escape-sequences repos/Novavero-AI/nova-nix/actions/jobs/<id>/logs`), `$GITHUB_STEP_SUMMARY` blocks:

| nixpkgs | reference Nix | visited | evaluate (drvPath) | match upstream | throw/assert | nova-nix wall | upstream wall |
|---|---|--:|--:|--:|--:|--:|--:|
| unstable | 2.36.0 | 123591 | 96367 | **96367** | 17462 | 2115 s (62 procs) | 820 s (25 procs) |
| 26.05 | 2.34.9 | 117281 | 91020 | **91020** | 17606 | 2691 s (59 procs) | 1003 s (24 procs) |
| 24.11 | 2.24.9 | 83355 | 72767 | **72767** | 4841 | 1466 s (42 procs) | 591 s (17 procs) |

- **100% drvPath agreement** on every attribute that evaluates, on three nixpkgs/Nix pairings.
- "fail where tryEval cannot catch": 0 in all three rows.
- **Wall time is about 2.5-2.7x upstream's**, and nova-nix needed more evaluator processes. ASSUMED: more processes means
  it ran out of per-process memory budget more often.
- **Memory pass (unstable):** both runs had a 12 GiB cgroup and both were OOM-killed. nova-nix had forced **32059 of
  96367** attributes, upstream **78194 of 96367** (same log). ASSUMED: about 2.4x the memory per attribute.
- **Caveat:** issue #700 (open), "CI: the scoreboard runs only on dispatch and passes with drvPath differences". A green
  scoreboard does not by itself prove a match. I read the match counts from the tables.

### Per-PR parity, MEASURED setup

`.github/workflows/parity.yml` has a matrix of three nixpkgs revs, each paired with a Nix version:

- 24.11 / 2.24.9 (`50ab793786...`)
- 26.05 / 2.34.9 (`6f06d204d8...`)
- unstable / 2.36.0 (`619c39f6ea...`)

Steps:

- drvPath cases (`.github/parity/drvpath-cases.txt`)
- the evaluation case set (`eval-cases.sh`, 2221 lines)
- derivation probes
- `derivation show` JSON
- "Upstream substitutes from a cache nova-nix pushes"
- profiles and `builtin:buildenv` vs upstream

Recent Parity runs on PR, merge_group and release branches concluded `success`. Push-to-main runs are `skipped` because
the merge queue tested them (workflow runs API). `test/data/derivation-divergences.txt`, the list of known differences,
holds only its header, so there are no listed divergences.

### Language test suite

- **Not run.** No `eval-okay`/`eval-fail` files are in the tree (`git/trees/main?recursive=1`, 718 entries), and GitHub
  code search for `eval-okay` in the repo returns 0.
- Conformance is measured by differential evaluation against upstream (the scoreboard, `eval-cases.sh`), not by
  CppNix's `tests/functional/lang`.
- Open eval divergences in error behaviour:
  - #911 (order of undefined-variable errors)
  - #890 (`ceil`/`floor` precision)
  - #881, #871 (error wording)

### Store, daemon and derivation compatibility

- **Store paths:** identical hashing. Downloads from cache.nixos.org verify signatures (README).
- **Store DB:** its own SQLite in `<store>/.nova-nix/`. **It does not read upstream's database or roots.**
- **Through upstream's daemon:** the README says a command "goes through a daemon, nova-nix's or upstream's". But issue
  #797 (open) says "nova-nix cannot work through upstream's daemon, so on a multi-user Nix machine it only reads the
  store". The two conflict. Treat it as NOT working.
- **Daemon server:**
  - upstream protocol, floor 1.18 (Protocol.hs)
  - #801 "adds from clients older than protocol 1.25 are refused"
  - #798 "garbage collection is refused"
  - #790 "querying substitutes, warnings, hangups and the copy-path activity differ"

## 5. Features, limitations, issues, maintenance

### Features (README)

- `build --check` rebuild comparison.
- `trust` (the fixed-output derivations a closure bottoms out in).
- `derivation show [--recursive]` emitting upstream's JSON.
- `push` to a nova-cache server or a signed `file://` cache.
- `profile`.
- Windows native store and builds.
- nix.conf and `NIX_CONFIG` handling.

### Not implemented (README Status)

- "flakes, `nix-shell`, `nix develop` on Windows, a multi-user install that starts `nova-nix daemon` at boot, and the
  daemon as a Windows service".
- "`build` builds one derivation, where `nix-build` builds each one in a list or set".
- "A target is a file, a directory or a `<NAME>` the search path finds, not a URL".
- "`builtins.fetchGit` runs `git` from `PATH`".
- Windows and default-macOS builds are unsandboxed.

### Open issues

111 open issues and 1 open PR (`gh api search/issues`). Highlights:

- **Sandbox hardening gaps on Linux:**
  - #678 no seccomp filter
  - #680 a fixed-output build shares the host network namespace
  - #791 no no-new-privileges, Landlock or personality
  - #682 `builtin:fetchurl` runs in-process
- **CLI and store gaps:**
  - #825 "no instantiate command, so a tool that runs nix-instantiate cannot use nova-nix"
  - #690 no nix-shell
  - #813 no store optimisation
  - #811 no `profile upgrade`
  - #664 "the substitute setting is ignored"
  - #663 failed build exits 1 instead of 100/101/102
- **Windows:**
  - #860 ripgrep x64 vs ARM64 build differs in bytes
  - #852 `extra-platforms` not read

### Maintenance

- Very active. CI runs 1865, Parity runs 1618, Scoreboard runs 85 (workflow runs API).
- Releases: 0.1.0.0 on 2026-02-24 to 0.12.0.0 on 2026-12-07, 22 changelog entries (`CHANGELOG.md` headings).
- Last 100 commits by git author name: AniAthena 60, "Dev" 40. The repo is effectively one main developer plus one or
  two others.

## 6. License

Apache-2.0 (`gh api repos/Novavero-AI/nova-nix` `license.spdx_id`; `nova-nix.cabal` `license: Apache-2.0`; LICENSE and
NOTICE files).

## 7. When to pick it / when not

Pick it:

- **Nix on Windows natively,** no WSL, with a from-seed bootstrapped toolchain. This is the only option in this group
  that does it.
- **Evaluate nixpkgs with upstream-identical drvPaths** from a non-C++ implementation. It has the strongest measured
  result in this group: 100% drvPath match on ~96k attrs of nixpkgs-unstable vs Nix 2.36.0.
- **A second, independent evaluator** to cross-check upstream (differential testing), with signed cache substitution.

Do not pick it:

- On a NixOS box or a multi-user Nix install. It keeps its own DB, refuses stores upstream manages, cannot go through
  upstream's daemon (#797), and has no flakes, no nix-shell and no `nix-instantiate` command.
- For speed or memory. Measured ~2.6x upstream wall time on the full walk, and ~2.4x memory per attribute in the OOM
  pass.
- When build isolation matters on Linux: no seccomp and a shared netns for FODs (#678, #680). On Windows and macOS builds
  are unsandboxed.
- Via nixpkgs. `haskellPackages.nova-nix` is 0.6.0.0 and marked broken.

## Gaps

- **Scoreboard artifacts** (20-30 MB zips) were not downloaded, because `/tmp` is tmpfs. The figures come from the job
  logs' step-summary blocks only.
- **Second and third contributors' roles:** I did not verify whether aoinoikaz, AniAthena and "Dev" are the same person
  or company staff.
- **novavero.ai docs:** checked reachable (HTTP 200) but not read. The CLI reference and architecture site are cited only
  via the repo's `docs/` and README.
- **macOS and Windows parity:** I did not find whether they run the scoreboard. The visible scoreboard jobs are
  x86_64-linux walks.
- **Pipe operators:** the "not implemented" claim rests on a grep of two parser files, not on running anything.
