+++
name = "nix-alt-fix"
description = "fix -- reimpl, last commit 2026-11-29: \"a fast, parallel evaluator and command-line tool… from-scratch implementation, not a wrapper\". Bytecode VM, parallel lazy eval, parallel GC. \"speaks"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# fix

class: reimpl | report status: active | runnable CLI: yes (`fix`) | in nixpkgs: no (nixpkgs has no `fix` attr)

live repo status, read 2026-12-08T04:00:42Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-11-29T23:08:30Z", "last_commit": "2026-11-29T15:48:42Z", "default_branch": "main", "stars": 185, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/psyclyx/fix
- **Language / license:** Zig, MIT.
- **Status:** active. Last commit 2026-11-29 (GH API).
- **What:** "a fast, parallel evaluator and command-line tool… from-scratch implementation, not a wrapper". Bytecode VM, parallel lazy eval, parallel GC. "speaks the Nix daemon protocol for store operations and builds".
- **Compatibility:** drvPath differential over ~80,000 nixpkgs CI jobs against reference Nix. Lix/snix language suites (README).
- **CLI:** `fix instantiate`, `fix run --flake`.

## deep dive (22-fix.md, subagent report, URL per claim)

# 22. fix (psyclyx)

All facts were fetched on 2026-12-08 UTC through `gh api` (including CI job logs) and raw.githubusercontent.com. Labels: **MEASURED** means test or benchmark output exists. **SELF-REPORTED** means it is only in prose. **CONFIRMED** means I checked it this session.

## 1. What it is, who runs it, why

- Repo: https://github.com/psyclyx/fix. Description: "Fast nIX language evaluator" (`gh api repos/psyclyx/fix`).
- Maintainer: psyclyx, an individual. Contributors (`gh api repos/psyclyx/fix/contributors`):
  - psyclyx 1823 commits
  - dan-v 14
  - RossComputerGuy 13
  - wyattgill9 2
  - 0xcaff 2
  - domenkozar 1
- From the README (https://github.com/psyclyx/fix/blob/main/README.md):
  > "`fix` is a fast, parallel evaluator and command-line tool for the Nix language, written in Zig."
  > "It is a from-scratch implementation, not a wrapper around the Nix evaluator. … It is intended to run existing Nix expressions and produce the same values and derivations while making evaluation faster."
  > "`fix` also treats the evaluator as something you should be able to inspect."
- No Discourse announcement found. One WebSearch, "psyclyx fix Nix evaluator Zig discourse", returned only a LibHunt listing (https://www.libhunt.com/r/psyclyx/fix).
- AI usage:
  - The README makes no disclosure.
  - The last 100 commit messages contain no co-authored, claude or codex markers (rg over `gh api .../commits?per_page=100`).
  - A CI run exists on branch `claude/memory-allocation-strategy-csk4hc`, run 37209843369, 2026-10-04. That branch name suggests some Claude Code use.
  - The extent of AI use is UNKNOWN.

## 2. Architecture

- Language: Zig 0.16 (README "A direct build requires only Zig 0.16").
- Evaluator: parses, compiles to bytecode, and evaluates lazily on a VM (README).
  - **Parallel lazy evaluation.** "A thunk contains a `Future`: one fiber claims an unresolved thunk, while another fiber that reaches the same in-flight thunk can park".
  - Speculative forcing.
  - "a parallel generational garbage collector".
  - The concurrency protocols are "modeled in TLA+ … checked for safety, deadlock freedom, and liveness" (`model/`).
- Incremental evaluation (Unreleased, CHANGELOG.md): `fix eval --incremental` persists the heap image Adapton-style, and `--watch` is also supported.
- Store and builds: **a worker-protocol client only.** "Speaks the stable Nix worker protocol to CppNix and Lix daemons (Nix ≥ 2.4) over `daemon`, `unix://`, `tcp://`, and `ssh-ng://` stores." "`local`/`auto` stores and Lix's experimental `lix-xp-1` protocol are not implemented and fail explicitly — nothing falls back to an installed Nix." (README; docs/store-compatibility.md)
- It has no local store backend: `local`/`auto` "need a native local-store backend … which does not exist yet" (docs/store-compatibility.md).
- CLI: its own command set, not `nix`-compatible argv:
  - `eval`, `instantiate`, `build`, `run`, `shell`, `print-dev-env`
  - `repl` (with a VM explorer and a source-level debugger)
  - `parse` (same JSON AST as `nix-instantiate --parse`)
  - `disasm`, `flake`
  - `switch` (NixOS, nix-darwin and Home Manager activation; "experimental")
- `builtins.nixVersion` deliberately reports `2.18.3`, which it calls "the evaluator compatibility baseline" (README).

## 3. Install / use (copied)

From the README:
```console
$ git clone https://github.com/psyclyx/fix
$ cd fix
$ zig build --release=fast
```
or
```console
$ nix-shell --run 'zig build --release=fast'
```
Then:
```console
$ ./zig-out/bin/fix eval -E '1 + 2'
$ ./zig-out/bin/fix build -A fix
$ fix run --flake nixpkgs#hello
$ fix shell -p ripgrep jq
```

Module install (README), non-flake:
```nix
let
  fixSource = /path/to/a/pinned/fix;
  fixProject = import fixSource {};
in {
  imports = [ fixProject.homeManagerModules.fix ];
  programs.fix.enable = true;
}
```
Also available: `nixosModules.fix` and `darwinModules.fix`. A direnv integration provides `use fix` and `use fix_flake`.

Other channels:
- **No flake.nix.** The repo root has `default.nix` and `shell.nix` and no `flake.nix` (`git/trees/main`). Issue #51 "Request: make project buildable with flakes" is open.
- nixpkgs: none. `pkgs/by-name/fi/fix/package.nix` returns 404 on master.
- Releases: v0.1.0 2026-07-28, v0.2.0 2026-08-02, v0.3.0 2026-08-03 (`gh api repos/psyclyx/fix/releases`). Nothing has been tagged in four months, and the incremental, perf and GC work is "[Unreleased]" in CHANGELOG.md.

## 4. Compatibility with CppNix: measured vs self-reported

**Language conformance (MEASURED in CI, when it runs).**
- `zig build test-lang` runs the **Lix** `tests/functional2/lang/` and **snix** `contrib/nix-language-test-suite/` corpora (test/lang/README.md).
- "There is no known-failures list." Any fail exits non-zero, and `blocked` is reserved for missing external dependencies (test/lang/README.md).
- **It does not run CppNix's own `tests/functional/lang`.**

**Whole-nixpkgs drvPath differential (MEASURED in CI, CONFIRMED).**
- `test/nixpkgs/run.sh` evaluates the nixpkgs CI job universe (`test/nixpkgs/outpaths.nix`) with fix and a reference `nix-instantiate`, and compares drvPaths per attribute.
- CI shards it into 12 chunks per system, in "default" and "tight" GC-budget lanes, on x86_64-linux and aarch64-linux (`.github/workflows/ci.yml`, job `nixpkgs-eval`).
- Evidence: in CI run 44388723350 (2026-11-18, commit cd91c7f9) all nixpkgs chunk jobs succeeded. The chunk-0 x86_64 log shows `total 3575  match 3575` and `drv-mismatch: 0` on both the cold and warm compile-cache passes (`gh api repos/psyclyx/fix/actions/jobs/<id>/logs`).
- Reference Nix in that run: **Nix 2.35.6**, installed by `cachix/install-nix-action@v31` (log line `releases.nixos.org/nix/nix-2.35.6/install`).
- That version is not pinned in the repo. It floats with the action's default.
- The README's "about 80,000 derivations" is SELF-REPORTED. I only saw chunk 0's count, which is 3575 top-level names. I did not sum all chunks.

**Benchmark-fixture differential.** `zig build test-bench-fixtures` compares strict JSON results of every benchmark fixture against reference Nix. It runs in CI on x86_64.

**Current CI state (CONFIRMED, important).**
- The **CI on main has failed on every push since 2026-10-05.** Workflow ci.yml runs: 2026-10-05, 2026-11-18, and five runs on 2026-11-29, all `failure`. The last full success was 2026-09-28 (run 36468329727, all 82 jobs success).
- In the 2026-11-18 run, 79 jobs passed. "Language conformance" failed on all three platforms because `builtins.fetchGit` of `https://git.snix.dev/snix/snix.git` failed (`error: PinResolutionFailed`). That is an infra failure, not a conformance regression (job log 135100253353).
- In the latest run (2026-11-29, dd54841d, 46321660622), build failures happened on aarch64-darwin, "ThreadSanitizer concurrency tests" failed on x86_64-linux, and "Test census" failed on aarch64-linux. **The nixpkgs differential jobs were skipped**, so **the current HEAD has no CI nixpkgs-parity evidence.**
- The nightly stress workflow has failed every day from 2026-11-30 to 2026-12-07. In run 47917323348:
  - All "TSan real-eval differential" jobs failed (nixos-desktop, nixos-hm, nixos-minimal, hm-profile at w=8 and w=16).
  - Several "gc detector" chunks failed (x86_64 chunks 5, 7, 8, 9; aarch64 chunks 5, 8).
  - This points to unresolved concurrency or GC bugs on HEAD.

**Store and daemon compatibility.**
- "CI exercises both CppNix and Lix daemons" (docs/store-compatibility.md). There is a `daemon / ${{ matrix.implementation }}` job in ci.yml, but it was skipped in the runs I inspected.
- The minimum protocol is 1.26+ (Nix ≥ 2.4).

**Performance (README "Performance"; bench/results/).**
- Pins, from `bench/results/provenance.md`:

| Pin | Value |
|---|---|
| Date | 2026-11-29 |
| fix commit | 07cd6f58 (unreleased HEAD) |
| CPU | Ryzen 9 5950X, 32 cores, 126 GiB |
| nix | 2.35.6 |
| lix | 2.95.4 |
| detsys | 3.24.3 |
| iets | **iets-0.2.0** (Oct 22) |

- Results (bench/results/realworld/nixos-desktop.md):

| Run | Time |
|---|---|
| fix (warm) | 355 ms |
| fix (cold) | 519 ms |
| iets (warm) | 392 ms |
| nix | 2490.8 ms |
| fix (inc), incremental resume | 8.3 ms |

- Label: **MEASURED, raw hyperfine JSON and markdown published.** "Correctness is checked separately by `zig build test-bench-fixtures`; it is not part of the timing script."
- Contradicting third-party measurement: iets's bench (https://github.com/numtide/iets/blob/main/bench/results/nixos-plasma.md, 2026-12-05) used **fix 0.3.0 (e0c1f6d6)**. It found `fix w1` **19.6% slower** than nix 2.36.0 on nixos-plasma and `fix w4` 1.9x faster.
- The two benchmarks disagree mainly because each used an older build of the other. fix's numbers come from unreleased HEAD, and iets measured the last tag.

## 5. Features, limitations, maintenance

**Features.**
- Parallel lazy evaluation with TLA+-checked protocols.
- A VM and heap explorer, a source debugger and Perfetto traces.
- Incremental evaluation (unreleased).
- `fix switch` for NixOS, nix-darwin and Home Manager (experimental).
- Runs a Game Boy emulator written in Nix (README "A less rigorous benchmark").

**Limitations.**
- "alpha-quality software under active development" (README).
- Exercised mainly on x86_64 Linux.
- No local store.
- No flake.nix.
- A CLI incompatible with `nix` argv.
- nixVersion is pinned to 2.18.3 semantics.

**Open issues**, 20 per `search/issues`. Selection:
- #73 fetchGit `DeltaChainTooDeep`
- #72 `builtins.match` is missing POSIX classes (`[:punct:]` etc.)
- #66 128 MiB read cap
- #61 JSON structured attrs don't escape control chars
- #53 and #52 pure-gated builtins visible in pure mode, not caught by tryEval
- #41 cross-fiber dependency cycle deadlocks
- #40 "strings compare equal to paths, and functions compare equal to themselves"
- #34 unbounded native recursion crashes
- #23 `foldl'` over `++` peaks at 3.75 GiB

Source: `gh api repos/psyclyx/fix/issues`.

**Maintenance.**

| Metric | Value | Source |
|---|---|---|
| Created | 2026-06-26 | API |
| Last push | 2026-11-29 | API |
| Commits | 1855 | Link header |
| Contributors | 6 | API |
| Stars / forks | 185 / 12 | API |
| Issues | 20 open, 36 total | `search/issues` |
| PRs | 12 open, 37 total | `search/issues` |

Last commits, 2026-11-29: VM and compiler perf work, plus "bench: update authoritative results and charts for 07cd6f58".

## 6. License

- MIT (GitHub API, and LICENSE: "Copyright (c) 2026 psyclyx").
- `LICENSES/` also carries `nlohmann-json-MIT.txt` and `zig-MIT.txt`.
- It is the only permissive license in this group.

## 7. When to pick it / when not

**Pick it when:**
- You want to inspect or debug Nix evaluation: the VM explorer, debugger and traces are unique here.
- You are experimenting with incremental or parallel eval.
- You want a permissive (MIT) evaluator codebase.
- You want a daemon client that works against both CppNix and Lix daemons over unix/tcp/ssh-ng.

**Do not pick it when:**
- You need a drop-in `nix` (different CLI, no local store).
- You need a release that matches the advertised performance: the last tag is v0.3.0 from August, and HEAD is unreleased.
- You need a currently green CI. HEAD CI has failed since October, the nixpkgs differential was skipped on the latest push, and the nightly TSan/GC differentials fail daily.
- You are on non-x86_64-linux platforms.

## Gaps

- I did not sum nixpkgs chunk totals across all 12 chunks to check the "~80,000" figure.
- I did not read the TSan or GC-detector failure logs, so the failure causes are UNKNOWN.
- I did not inspect the daemon CI job's scope.
- The AI-usage extent is UNKNOWN: there is no disclosure, only a `claude/` branch name.
- I did not read docs/architecture.md or docs/gc.md in depth.
- No Discourse thread found from one search.
