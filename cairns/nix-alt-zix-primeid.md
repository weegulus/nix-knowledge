+++
name = "nix-alt-zix-primeid"
description = "ZIX (primeid) -- lang-only (+ drv/store paths), last commit 2026-08-05: \"independent implementation of the Nix expression language in Zig — bit-for-bit compatible with Nix 2.34.7\". All 107 builtins. Produces store paths an"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-drv-store-paths"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# ZIX (primeid)

class: lang-only (+ drv/store paths) | report status: inactive since Aug | runnable CLI: yes (`zix`) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:49Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-08-05T10:01:15Z", "last_commit": "2026-08-05T10:01:14Z", "default_branch": "main", "stars": 0, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/primeid/zix
- **Language / license:** Zig, MIT.
- **Status:** last commit 2026-08-05 (GH API).
- **What:** "independent implementation of the Nix expression language in Zig — bit-for-bit compatible with Nix 2.34.7". All 107 builtins. Produces store paths and .drv files (README). Unrelated to #5.

## deep dive (28-zix-primeid.md, subagent report, URL per claim)

# 28. ZIX (primeid) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `d870ea00` (2026-08-05), `gh api repos/primeid/zix/commits`.

Not to be confused with #5 `RossComputerGuy/zix` (a C++-to-Zig port of Nix), or with nixpkgs' `zix`, which is
drobilla's unrelated C99 library (`meta.homepage = "https://gitlab.com/drobilla/zix"`, read from
https://raw.githubusercontent.com/NixOS/nixpkgs/master/pkgs/by-name/zi/zix/package.nix).

## 1. What it is, who runs it, why

- Repo description: "ZIX — the Nix expression language, reimplemented in Zig. Bit-for-bit Nix 2.34.7-compatible store
  paths, derivations and semantics — verified against real nix." (`gh api repos/primeid/zix`).
- README tagline: "An independent implementation of the Nix expression language in Zig — bit-for-bit compatible with
  Nix 2.34.7." (https://github.com/primeid/zix/blob/main/README.md).
- Who: one person. All 48 commits are by Magnus Lislevatn (`primeid`); the contributors API lists only `primeid 48`
  (`gh api repos/primeid/zix/contributors`). The GitHub profile bio is "Digital Wizard ... Machine Learning, Advanced AI
  concepts, Scaling AI systems" (`gh api users/primeid`). The LICENSE line is "Copyright (c) 2026 Magnus Lislevatn"
  (README).
- Why, in their words: "Compatibility is a testable property", "Fast", "Small and readable. ~9 500 lines of Zig, zero
  runtime dependencies", "Faithful to the original. Algorithms are modeled directly on Nix's own `parser.y`, `lexer.l`,
  `derivations.cc` ..." (README "Why ZIX?"). The longer rationale is `docs/analysis-notes.md`, "Why (and why not) rewrite
  Nix in Zig": "I believe the most interesting benefit is not necessarily raw performance, but maintainability and
  portability."
- Built in about 40 hours: first commit 2026-08-03T16:51Z ("Scaffold ZIX"), last 2026-08-05T10:01Z
  (`gh api repos/primeid/zix/commits?per_page=100`).
- AI disclosure: no `Co-Authored-By` or similar trailer in any of the 48 commit messages (checked with rg). But
  `docs/analysis-notes.md` contains text that reads as a pasted chat-assistant answer. It is introduced as "included in
  full", opens with "If you mean rewriting the Nix language or the Nix evaluator/implementation from C++/OCaml to Zig,
  there are several possible benefits", and closes with "Then I can also compare Nix vs. a hypothetical "Zig-Nix"
  architecture". Nix has no OCaml implementation. That this analysis text is LLM output is **ASSUMED** (strongly). Who
  wrote the code is **UNKNOWN**.

## 2. Architecture

It reimplements the **parser, the evaluator, the derivation/store-path math, and a small local builder and store**, all in
Zig 0.16.0. It does **not** talk to `nix-daemon` and does not use `/nix/store`'s SQLite DB. It keeps its own JSON
store index. Sources: the README "Architecture" table and `docs/architecture.md`.

- `lexer.zig` / `parser.zig`: a hand-written recursive-descent parser, "faithful to `parser.y`".
- `eval.zig`: a tree-walking lazy evaluator. Thunks move through the states `unevaluated/evaluating/done`.
  `call_depth` is the stack guard (docs/architecture.md).
- `builtins.zig` (157 KB): the primops. `drv.zig` handles ATerm and `hashDerivationModulo`. `store.zig` holds store
  paths, NAR and the JSON DB. `nixhash.zig` has its own SHA-256, md5, sha1, sha512 and nix32.
- `build.zig`: `zix build` plans a topological order, fork/execs builders, and checks fixed-output hashes. It has an
  optional bubblewrap sandbox (`--sandbox`): "--unshare-all (network/pid/mount ns), read-only root, tmpfs /tmp//run//dev,
  env scrubbing" (commit `90577b38`).
- Store DB: `<store-dir>/zix-db.json`, written atomically. The design notes say "No runtime dependency (no sqlite)"
  (https://github.com/primeid/zix/blob/main/docs/store.md).
- No external Zig dependencies: `build.zig.zon` has an empty `.dependencies` block (`gh api
  repos/primeid/zix/contents/build.zig.zon`). Fetchers shell out to `curl` and `git` (commit `de46f12c`: "fetchurl/
  fetchTarball/fetchzip (curl), fetchGit (git)").

## 3. Install / use

Not in nixpkgs under any name. `zix` there is the unrelated C library (see the top of this file). There are no releases
and no tags (`gh api repos/primeid/zix/releases` and `/tags` both return 0).

The flake exposes `packages.<system>.default` (version `0.1.0`, `zig build -Doptimize=ReleaseSafe`) and a devShell for
x86_64/aarch64 linux/darwin (https://github.com/primeid/zix/blob/main/flake.nix). So this should work (ASSUMED, not run):
`nix build github:primeid/zix`.

Copied from the README:

```console
$ zig build            # builds zig-out/bin/zix (ReleaseSafe by default)
$ zig build test       # 27 unit tests
$ zig build verify     # nix-vs-zix comparison battery (165 cases, needs `nix`)
$ zig build lang       # golden language tests
$ zig build fuzz       # structured fuzzing vs nix

$ zix eval -E '1 + 2 * 3'
$ zix eval --read-only -E '(builtins.derivation { ... }).drvPath' --raw
$ zix build --store-dir /tmp/zs examples/hello.nix
$ zix build --store-dir /tmp/zs --sandbox --dry-run x.drv
```

CLI: `zix eval [-E|FILE] [--impure] [--json] [-A] [--arg/--argstr] [--read-only]`, `zix parse`,
`zix build [--sandbox] [--dry-run]`, `zix gc [--delete]`, `--store-dir`, `-I`/`NIX_PATH`.

## 4. Compatibility with CppNix

| claim | status | evidence |
|---|---|---|
| "Every result is verified against real Nix 2.34.7 in CI" (README) | **FALSE as written** | `.github/workflows/ci.yml` installs only Zig, then runs `zig build`, `zig build test`, and one `zix eval --read-only` smoke command that prints a drvPath. Nothing compares it. No `nix` is installed, and `zig build verify` is never run. ROADMAP Phase 0's exit criterion, "`zig build verify` runs the full battery on CI (Linux)", is not met. |
| Six hard-coded store paths/drvPaths match Nix 2.34.7 (`toFile`, input-addressed, FO flat, FO recursive, input reference) | **MEASURED in CI against recorded values** | `src/tests.zig` test "eval: store paths match real Nix 2.34.7" asserts literal `/nix/store/...` strings "verified against `nix eval ... --raw` on Nix 2.34.7". The last CI run (`gh api repos/primeid/zix/actions/runs/30995699780/jobs`) passed on ubuntu, macos and windows. The expected values were recorded by the author, so this is a regression check, not a live diff. |
| "All 165 battery expressions produce identical output" (README) | **SELF-REPORTED, and the harness is lenient** | `tests/nix-vs-zix.sh` exists with exactly 165 `cmp1`/`cmp2` lines (counted with rg). Leniencies: (a) it compares only `head -3` of output; (b) if **both** outputs contain the string `error`, the case passes whatever the message; (c) about 9 cases test builtins or operators that Nix doesn't have or gates (`toUpper`, `toLower`, `take`, `drop`, `reverseList`, `bitNot`, `\|>`, `<\|`), so they "pass" because both sides error. `docs/architecture.md` admits that "156 are byte-identical (the rest are intentional: extra builtins and experimental operators)". Commit `ea21f801` says "verify 165/165". No run output is committed. |
| `import <nixpkgs> {}` evaluates, `pkgs.hello.name = "hello-2.12.3"` | **SELF-REPORTED** | README and commit `59abc40e`. No test or CI step does this. ROADMAP Phase 3 says `pkgs.hello.drvPath` "is blocked on a JSON-serialisation cycle" in `__structuredAttrs`. So **nixpkgs drvPath parity is not demonstrated even by the author**. The README shows only `.name`. |
| "All 107 Nix 2.34.7 builtins" | **SELF-REPORTED, partly stubbed** | `builtins.getFlake` (`src/builtins.zig` ~L725) accepts only `github:owner/repo`, git-clones it, and returns `{ outPath; type = "flake"; }`. It does not evaluate `flake.nix` or produce outputs. `parseFlakeRef` is a "Minimal flake-ref parser". So "implemented" means "the name exists". |
| Structured fuzz vs nix: "0 diffs on 600 cases" (commit `04235e37`) | **SELF-REPORTED** | `tests/structured-fuzz.sh` is a 13-production toy grammar. Note that `zig build fuzz` runs `tests/fuzz.sh` (a crash fuzz), not `structured-fuzz.sh` (build.zig), although the README says it is "structured fuzzing vs nix". |
| Source store paths for `fetchGit`/`fetchTree` | **Known divergence (documented)** | README: they "hash the full repository (including `.git`), while Nix uses git's tree hash — store paths for *sources* differ". |

Internal inconsistencies worth knowing:

- The README example evaluates `builtins.derivation { name = "t"; ... }` and shows the result
  `/nix/store/k79611g7...-testdrv.drv`. A derivation named `t` cannot produce a `-testdrv.drv` path. The unit test
  that produces `k79611g7...` uses `name = "testdrv"`.
- The builtin count varies by document: ~85 (`docs/analysis-notes.md`), ~90 (`docs/architecture.md`), 107 (README).
- The unit-test count also varies: 24, 26 and 27 across the same docs.

## 5. Features, limitations, maintenance

- Features: its own builder with an optional bubblewrap sandbox, `zix gc`, a JSON store DB, a static musl build
  (`zig build -Dtarget=x86_64-linux-musl`), and Windows/macOS evaluation (CI builds on all three).
- Out of scope / missing (ROADMAP, "Open decisions — resolved"): flakes (out for v1), binary-cache substitution (after
  1.0), and `zix build (import <nixpkgs> {}).hello` ("the one remaining milestone before 1.0"). No daemon protocol, so
  it cannot share `/nix/store` with a real Nix install. No performance comparison with Nix exists. The only speed claim is
  "A 50 000-element `foldl'` evaluates in ~80 ms" (README), with no script or output.
- Maintenance:
  - Last commit 2026-08-05. **No code activity for 4 months** as of 2026-12-07.
  - 0 stars, 0 forks, 0 issues/PRs ever (`gh api repos/primeid/zix`, `/issues?state=all`).
  - The only Actions activity since August is a daily "Close stale issues and PRs" workflow with nothing to close
    (`gh api repos/primeid/zix/actions/runs`).
  - CI: 36 runs; the last 15 are green, and the early failures were Windows/macOS porting
    (`gh api repos/primeid/zix/actions/workflows/ci.yml/runs`).
- No announcement found. NixOS Discourse search (`discourse.nixos.org/search.json?q=zix`) and HN Algolia search for
  `zix` since 2026-06 returned no relevant hits.

## 6. License

MIT (`gh api repos/primeid/zix` -> `MIT`; README "MIT — see LICENSE. Copyright (c) 2026 Magnus Lislevatn").

## When to pick it / when not

- **Pick it** to read a small (~9.5k-line), dependency-free Zig evaluator plus store-path/ATerm/NAR code, or as a source
  of hard-coded Nix 2.34.7 store-path test vectors (`src/tests.zig`).
- **Don't pick it** for real use:
  - The headline "verified against real Nix in CI" claim is not what CI does.
  - The comparison harness counts any two errors as a match.
  - nixpkgs `hello.drvPath` was blocked at the last commit.
  - `getFlake` is a stub.
  - It has its own store that is incompatible with `nix-daemon`.
  - One author, apparently a 40-hour sprint, and dormant since August.

## Gaps

- I did not run `zig build verify`, the lang tests or the fuzzers (read-only rules). Every "165/165" or "0 diffs" number
  is self-reported.
- CI step-level logs: the jobs API for run 30995699780 returned the job names but no step list, so I relied on the
  committed `ci.yml` for what CI runs.
- Whether `import <nixpkgs> {}` still evaluates at HEAD (after the later "Code-review fixes" commit) is unknown. No test
  covers it.
- Who wrote the code (human or LLM) is unknown. There are no trailers. The analysis doc looks pasted from a chat
  assistant (ASSUMED).
