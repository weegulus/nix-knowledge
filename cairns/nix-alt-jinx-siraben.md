+++
name = "nix-alt-jinx-siraben"
description = "jinx (siraben) -- reimpl (eval + store math), last commit 2026-07-16: \"JIT-compiling, garbage-collected Nix evaluator\". Cranelift JIT. Byte-identical .drv/store paths over a 467-fixture corpus. Daemon worker-protocol cli"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl-eval-store-math"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# jinx (siraben)

class: reimpl (eval + store math) | report status: active | runnable CLI: yes (`jinx`) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:43Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-08-03T22:40:45Z", "last_commit": "2026-07-16T02:19:00Z", "default_branch": "master", "stars": 9, "fork_of": null, "license": "LGPL-2.1"}`

## discovery report entry

- **URL:** https://github.com/siraben/jinx
- **Language / license:** Rust, LGPL-2.1.
- **Status:** active. Last commit 2026-07-16 (GH API).
- **What:** "JIT-compiling, garbage-collected Nix evaluator". Cranelift JIT. Byte-identical .drv/store paths over a 467-fixture corpus. Daemon worker-protocol client, flakes. `jinx` binary with `nix-instantiate` and `nix eval` personalities. Validated against Nix 2.36.0pre (README).

## deep dive (24-jinx.md, subagent report, URL per claim)

# 24. jinx (siraben) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `master` HEAD `a502f4e1` (2026-07-16), `gh api repos/siraben/jinx/commits`.

Not to be confused with #57 `fzakaria/jinx` (a Nix-to-TypeScript transpiler).

## 1. What it is, who runs it, why

- Repo description: "A JIT-compiling, garbage-collected Nix evaluator in Rust — byte-exact language conformance,
  wire-compatible derivations/store paths, flakes, at-or-above C++ Nix performance" (`gh api repos/siraben/jinx`).
- README tagline: "byte-identical `.drv` files, store paths, and evaluation output (error messages and traces included)
  across the entire language conformance corpus" (https://github.com/siraben/jinx/blob/master/README.md).
- Who: one person. All 137 commits are by Ben Siraphob (`siraben`); contributors API lists only `siraben 137`
  (`gh api repos/siraben/jinx/contributors`).
- Why: the README gives no motivation beyond the tagline and the speed/conformance claims. Not found.
- Built fast: first commit 2026-07-06 ("M0: workspace, cranelift smoke test, conformance runner (466/467 vs oracle)"),
  last commit on `master` 2026-07-16. 137 commits in 10 days (`gh api --paginate repos/siraben/jinx/commits`).
- AI disclosure: no `Co-Authored-By`/Claude/Codex trailer in any commit message (checked all 137). Two open PR branches
  are named `agent/memory-efficiency` and `agent/parallel-nixpkgs-review` (`gh api repos/siraben/jinx/branches`).
  Whether it was agent-written is **UNKNOWN**; the branch names hint at it (ASSUMED).

## 2. Architecture

Reimplements the **evaluator plus the store-path / derivation math**, and is a **client** of the real `nix-daemon`.
It does not implement a daemon, builder, substituter or `nix build` scheduling (README "Known limitations").

Crates (README "Layout"):

- `jinx-syntax`: hand-written lexer/parser, "byte-exact `--parse` pretty-printer and parse-error strings".
- `jinx-eval`: GC heap, bytecode compiler, VM, "all builtins", string contexts, printers, its own POSIX-ERE regex engine.
- `jinx-jit`: Cranelift JIT, "all 40 opcodes; off by default — `--jit` wins only on compute-dense code".
- `jinx-store`: store-path math, ATerm + `hashDerivationModulo`, NAR, "daemon worker-protocol client".
- `jinx-fetch`, `jinx-flake`: fetchers (path, git+file), `flake.lock`, flakerefs, registry.
- `jinx-cli`: one `jinx` binary with a `nix-instantiate` personality (default), `jinx eval` (`nix eval` personality) and
  `jinx search`.
- `jinx-conformance`: "parallel runner replicating upstream `lang.sh` semantics".

Design choices (README, `bench/REPORT.md`):

- GC: "non-moving sticky-mark generational mark-region (Immix-style ...) parallel work-stealing mark". Trades memory for
  speed on purpose: "its non-moving generational GC keeps a larger resident set than C++ Nix's Boehm collector".
- Values are stable pointers to 16-byte cells; forcing overwrites the thunk cell in place (REPORT "GC and
  representation conclusions").
- Targets "Nix master (2.36.0pre, worker protocol 1.39) on aarch64-darwin" (README).
- `jinx search` keeps an eval cache in "Nix's exact SQLite schema", but cannot yet share Nix's actual cache file (README).
- Vendors `derivation.nix` and `call-flake.nix` verbatim from NixOS/nix (README "License & provenance").

## 3. Install / use

No Nix packaging. The tree has no `flake.nix` or `default.nix` (`gh api repos/siraben/jinx/git/trees/master?recursive=1`).
Not in nixpkgs: `pkgs/by-name/ji/jinx/package.nix` on nixpkgs master returns 404 (checked with curl). No releases or tags
(`gh api repos/siraben/jinx/releases`, `/tags` both empty).

Copied from the README:

```sh
cargo build --release -p jinx-cli

# nix-instantiate personality
./target/release/jinx --readonly-mode /path/to/nixpkgs -A hello
./target/release/jinx --eval --strict -E '1 + 1'

# nix eval personality (flakes)
./target/release/jinx eval --extra-experimental-features 'nix-command flakes' \
  --raw /path/to/nixpkgs#hello.drvPath

./target/release/jinx search /path/to/nixpkgs ripgrep
```

For the published benchmark numbers you need a PGO build: `bash bench/pgo-build.sh` (README). Knobs: `--jit=on|off`,
`JINX_JIT*`, `JINX_GC_*` env vars (README).

## 4. Compatibility with CppNix

| claim | status | evidence |
|---|---|---|
| Language suite "466 pass / 0 fail / 1 skip", byte-exact stdout+stderr incl. `--show-trace` (README) | **SELF-REPORTED** | No CI exists (no `.github/` in the tree). No result file is committed. The runner reads the corpus from an outside NixOS/nix checkout (`--corpus`), and no corpus commit is pinned in the repo, so the run can't be reproduced to an exact Nix commit. The runner is real code (`crates/jinx-conformance`), and the README gives the command. |
| The same suite passes under forced JIT + GC stress (`JINX_JIT=1 JINX_JIT_THRESHOLD=0 JINX_GC_STRESS=1`) | **SELF-REPORTED** | `bench/REPORT.md` "Validation": "the published campaign passed 466/0/1". No log. |
| Byte-identical `.drv` paths for `hello`, `firefox`, ISO, a "49-package sample" (README) | **SELF-REPORTED**, partly backed | The benchmark harness says "Every evaluator benchmark first requires byte-identical output ... Derivation workloads additionally require identical `.drv` paths" (`bench/REPORT.md`). So the `hello`/`firefox`/ISO benchmark runs imply parity on that machine. The 49-package sample has no committed artifact. |
| Golden store-path / NAR / derivation tests | **MEASURED by the repo's own tests, not run by me** | `crates/jinx-store/tests/golden_{derivation,hash,nar,store_path}.rs` and `wire.rs` exist. The commit message says "store path golden tests vs real nix" (2026-07-06). I did not run them. |
| Store compat: writes `.drv`, `toFile`, `path`, IFD builds through the real `nix-daemon` (README) | **SELF-REPORTED** | `crates/jinx-store/tests/daemon.rs` exists. Worker protocol 1.39 is claimed. |
| Flakes: `nix eval` parity, `flake.lock` v5-7, `path` + `git+file` only, no lock generation | **SELF-REPORTED** | README / `KNOWN_DIVERGENCES.md` |

Itemised differences from CppNix are listed in `KNOWN_DIVERGENCES.md`
(https://github.com/siraben/jinx/blob/master/KNOWN_DIVERGENCES.md):

- `unsafeGetAttrPos` on inline attrs in the top-level `--eval` file differs on purpose ("jinx reports the true
  line/column").
- Pathological regexes: jinx's linear PikeVM returns `null` where `std::regex` aborts.
- macOS symlinked absolute paths: the error source excerpt differs.
- `builtins.fetchGit` and `builtins.storePath` are **not implemented** (they error). No `github:`/tarball/network-git
  fetchers. No flake lock generation.
- In `--readonly-mode` / `dummy://`, store validity is checked against the filesystem, so some IFD and unrealised-path
  errors don't fire the way they do in C++ Nix.
- `fromJSON`/`fromTOML` parse-error wording differs (serde vs nlohmann/toml11).
- Every `path`/`git+file` flake fetch extracts to a temp dir that lives as long as the process. That is "~1.5 GB
  extracted" per eval for nixpkgs.

## 5. Performance (claims vs raw data)

Raw benchmark data is committed. It is **MEASURED by the author, on one machine**:

- `bench/results/metadata.txt`: timestamp 2026-07-16, Apple arm64 Darwin, `jinx_commit=582157c8`, `jinx_dirty=no`. The
  oracle was `nix-instantiate (Determinate Nix 3.17.3) 2.33.3`, not the "2.36.0pre" the README says it was validated
  against. Also nixpkgs `96751110`, hyperfine 1.20.0.
- `bench/results/hello.json`: C++ Nix mean 0.2265 s (sd 0.0036), jinx (JIT off) mean 0.1536 s (sd 0.0057). 10 runs each.
  That is the README's "~1.47x".
- `bench/results/rss.txt`: jinx uses more peak memory. hello 166.9 MB vs 142.3 MB, firefox 545.6 MB vs 424.5 MB, ISO
  1.949 GB vs 1.854 GB.
- README cold `nix search` workload: C++ Nix 12.5 s wall vs jinx 14.4 s wall, so **jinx is slower in wall time cold**,
  though lower in CPU time (17.4 s vs 19.7 s). A hot cache hit is 0.35 s.
- README Status says "x86_64-linux validated". **No x86_64-linux result file is in the tree.** The only metadata file is
  the Darwin run. So that claim is **SELF-REPORTED**.
- `bench/REPORT.md` documents changes kept and rejected, with instruction and cycle counts. It is unusually candid,
  and it lists the rejected candidates too.

## 6. Features, limitations, maintenance

- Features: JIT (opt-in), parallel GC, `jinx search` with a hot/cold SQLite eval cache, flakes (limited), a `nix eval`
  personality.
- Out of scope (README): `nix build`, substituters, the daemon server, `nix repl`, the debugger. Nix's own eval cache
  (`~/.cache/nix/eval-cache`) is not implemented.
- Maintenance (`gh api repos/siraben/jinx`, `/pulls`):
  - Last `master` commit 2026-07-16.
  - `pushed_at` 2026-08-03 (PR branches).
  - 9 stars, 0 forks.
  - Open "issues" are 3, all PRs by siraben: #3 `jinx review` nixpkgs-review eval, #4 parallel nixpkgs-review, #5 memory
    reduction. None are merged.
  - 0 real issues ever filed.
  - **No activity for about 4 months** as of 2026-12-07.
- No CI at all.

## 7. License

LGPL-2.1 per the GitHub API (`gh api repos/siraben/jinx` -> `LGPL-2.1`). The README says "LGPL-2.1-or-later (see
`COPYING`), matching upstream Nix".

## When to pick it / when not

- **Pick it** to study or benchmark a fast evaluator design. Its benchmark methodology and divergence list are the most
  candid of this group. Or to try a faster `nix-instantiate`/`nix eval` on a pinned nixpkgs with an existing
  `flake.lock`, with the real daemon behind it.
- **Don't pick it** as a daily driver:
  - No packaging and no CI.
  - A single maintainer, quiet since July.
  - No `fetchGit`/`storePath`/`github:` fetchers and no flake lock generation, so most real flakes with GitHub inputs
    won't evaluate unless the inputs are `path`/`git+file`.
  - Higher RSS than C++ Nix.
  - Every speed number comes from one Apple laptop.

## Gaps

- I did not run the conformance suite or the benchmarks (read-only rules). Every pass count is self-reported.
- The NixOS/nix commit of the "467-fixture corpus" is not recorded in the repo. Not found.
- The 49-package parity sample has no committed list or result. Not found.
- The x86_64-linux validation artifact was not found (searched the tree and `bench/results/`).
- Announcement or discussion: I searched the NixOS Discourse for `jinx` (posts after 2026-01-01) and for
  `siraben evaluator` (https://discourse.nixos.org/search.json?q=...). No topic about this project came up. Downstream
  users: not found.
