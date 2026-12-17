+++
name = "nix-alt-tsnix"
description = "tsnix -- lang-only (Snix wrapper), last commit 2026-10-27"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-snix-wrapper"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# tsnix

class: lang-only (Snix wrapper) | report status: active | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:01:14Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T18:59:50Z", "last_commit": "2026-10-27T13:59:50Z", "default_branch": "main", "stars": 2, "fork_of": null, "license": "GPL-3.0"}`

## discovery report entry

- **URLs:** https://github.com/LiAlH4qwq/tsnix, https://lialh4qwq.github.io/tsnix/ (homepage, not fetched)
- GPL-3.0. "Minimal Nix-language evaluator built on snix-eval — no store, JSON out." Last commit 2026-10-27 (GH API). Derivative of #16.

## deep dive (63-tsnix.md, subagent report, URL per claim)

# 63. tsnix -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `3a8458d8` (2026-10-27), `gh api repos/LiAlH4qwq/tsnix/commits`. Version 0.2.0 (`Cargo.toml`).

## 1. What it is, who runs it, why

- Repo description: "Minimal Nix-language evaluator built on snix-eval — no store, JSON out." Homepage
  https://lialh4qwq.github.io/tsnix/ (`gh api repos/LiAlH4qwq/tsnix`).
- README: "`tsnix` is short for **tiny snix-eval CLI**: a minimal, embeddable Nix-language evaluator built solely on
  `snix-eval`. It contains no Nix store: it evaluates the Nix language and emits JSON/raw/Nix output, so you can generate
  configuration where the `nix` binary is unavailable or too heavy — for example an Android Magisk/KernelSU module or an
  embedded device." (https://github.com/LiAlH4qwq/tsnix/blob/main/README.md).
- Also: "`tsnix` is deliberately **not** a `nix` clone. It has a small, modern, agent-friendly interface". Priority:
  "correctness > performance > readability > elegance. Store operations are therefore never faked — they are rejected
  with a clear error."
- Who: LiAlH4 (`LiAlH4qwq`). The contributors API lists only `LiAlH4qwq 15`. Docs are bilingual (English and
  `README.zh-CN.md`).
- AI: no `Co-Authored-By` trailers (rg over all 15 commits). The repo ships a 10.7 KB `AGENTS.md` ("Instructions for AI
  agents working with or on `tsnix`"). Who wrote the code is **UNKNOWN**. That it was agent-assisted is **ASSUMED** from
  `AGENTS.md` and the "agent REPL" focus.

## 2. Architecture

A **thin CLI and library wrapper around snix-eval** (#16 in the discovery list). It reimplements nothing of the language
itself. Evaluation semantics are snix-eval's. Source: https://github.com/LiAlH4qwq/tsnix/blob/main/docs/architecture.md.

- The dependency is `snix-eval` from git, `rev = "f393b22aa9b8e0e74c9e8d67f15454409299e510"`, `default-features = false`
  (`Cargo.toml`).
- Pipeline:
  1. Read the source.
  2. Compose a program: an `--arg` prelude, then wrap the input in `builtins.toJSON (…)` or `builtins.toString (…)`.
  3. Run `Evaluation::builder_pure()` with stubs installed.
  4. Evaluate strictly or lazily.
  5. Render.

  JSON goes through `builtins.toJSON` "so ... byte-for-byte Nix-compatible JSON through the public API".
- **No store, by design.** `stubs.rs` overrides `derivation`, `derivationStrict`, `fetchurl`, `fetchTarball`, `fetchGit`,
  `fetchMercurial`, `fetchTree`, `writeFile`, `toFile`, `storePath`, `path`, `filterSource`, `placeholder`,
  `scopedImport` and `storeDir`. Each throws `tsnix::no_store`. With `--io none` (the default) it also stubs `import`,
  `readFile`, `readDir`, `pathExists`, `getEnv`, `hashFile` and `currentTime`.
- Extras that are not in Nix:
  - A pure-Nix `std` library (`src/stdlib.nix`, exposed as `builtins.std` and a bare `std`).
  - Stable error codes (`TSNIX-NO-STORE`, ...).
  - `tsnix schema` (the CLI contract as JSON).
  - A REPL with "friendly" and "agent" (Lix ENQ / JSONL) modes.
  - An experimental wasm build.
- Build profile: `lto = "fat"`, `opt-level = "s"`, `strip` (Cargo.toml).

## 3. Install / use

Not in nixpkgs (`pkgs/by-name/ts/tsnix/package.nix` on master returns 404). Not on crates.io: "`snix-eval` is a git-only
dependency and Cargo cannot package those for a registry" (README).

Copied from the README:

```console
$ cargo build --release          # or: cargo install --path .
$ nix build                 # host binary
$ nix build .#static        # static musl binary for embedded targets
$ nix build .#android       # static musl build for Android root shells
$ nix build .#termux        # the same binary, for Termux
$ nix build .#wasm          # wasm32-wasip1 build (experimental)
$ nix run . -- eval -e '1 + 1'

$ tsnix eval -e '{ a = 1; b = [ true null ]; }'
$ tsnix eval -f config.nix --io local
$ tsnix eval -e '...' --argstr host example.com --arg port 8080
$ tsnix eval -e '"hello ${builtins.currentSystem}"' --format raw
$ tsnix repl            # or: tsnix repl --agent / --protocol json
$ tsnix schema --pretty
```

The README says "Prebuilt binaries for `v*` tags are attached to GitHub Releases". **There are none.** `gh api
repos/LiAlH4qwq/tsnix/releases` and `/tags` are empty, and the Release workflow has 0 runs. The "Release 0.2.0" commit
(`4cab546e`) was never tagged.

## 4. Compatibility with CppNix

| claim | status | evidence |
|---|---|---|
| "compatible with Nix's evaluation semantics (verified against real `nix` in the test suite)" (README) | **Weak, likely never run in CI** | `tests/cli.rs` `matches_nix_json_when_available` compares **3 expressions** with `nix eval --json`, and **skips silently** when `nix` isn't on PATH. CI (`ci.yml`) runs `nix flake check`, `nix build .#tsnix` and `nix build .#docs`, so the cargo tests run inside the Nix build sandbox, where `nix` is not an input of `rustPlatform.buildRustPackage` (`nix/package.nix`). So the cross-check is almost certainly skipped in CI (ASSUMED). |
| `--format json` has "exact Nix behaviour" | **ASSUMED reasonable** | It is literally snix-eval's `builtins.toJSON`. Correctness then rests on snix-eval (see #16). |
| Derivations / store paths | **N/A by design** | Rejected with `TSNIX-NO-STORE`. No drvPath parity, and it cannot evaluate nixpkgs packages. |
| Language conformance | **Inherited from snix-eval at rev `f393b22a`** | tsnix runs no conformance suite of its own. Not found: any nix-conformance or `tests/functional/lang` run in this repo. |
| CI green | **MEASURED** | 18 CI runs; the latest (2026-12-07, PR branch `snix/update`) is `success`, and the last `main` push (2026-10-27) is `success` (`gh api .../workflows/ci.yml/runs`). That covers the build, cargo tests, `nix flake check` and the docs. |

## 5. Features, limitations, maintenance

- Features:
  - A tiny, store-free JSON generator, with static musl, Android/Termux and wasm targets.
  - A stable machine-readable contract (`schema`, JSON diagnostics with spans, fixed exit codes).
  - An embeddable Rust API (`tsnix::evaluate`).
  - The `std` library and an agent-oriented REPL.
- Limitations:
  - No store, derivations or fetchers, so it cannot evaluate nixpkgs packages. Real `nixpkgs.lib` use is
    plausible with `--io local`, but untested here (UNKNOWN).
  - `--format nix` is "best-effort" (paths become strings, functions are rejected).
  - The docs disagree with each other: `AGENTS.md` lists "a REPL" under **Non-goals**, while the README and code ship one.
- Maintenance:
  - Last commit on `main` was 2026-10-27, a merged snix-eval bump.
  - A weekly `update-snix` workflow keeps force-pushing PR #4 ("update snix-eval to 6a89bb92...", opened 2026-11-09,
    still **open**). Its CI is green, but nobody has merged it in 4 weeks (`gh api repos/LiAlH4qwq/tsnix/issues?state=all`,
    `/branches`). That PR branch is why `pushed_at` is 2026-12-07.
  - 2 stars, 0 forks, 0 issues; the 4 PRs are all bump PRs.
- Announcement: none found (Discourse search `tsnix`, HN Algolia `tsnix`: no relevant hits).

## 6. License

GPL-3.0-only (`Cargo.toml` `license = "GPL-3.0-only"`; `gh api` -> `GPL-3.0`). README: "matching `snix-eval`".

Note: `Cargo.toml` sets `repository = "https://git.snix.dev/snix/snix"`, and `nix/package.nix` sets
`meta.homepage = "https://git.snix.dev/snix/snix"`. Both point at upstream snix, not at this repo.

## When to pick it / when not

- **Pick it** to turn Nix expressions into JSON/config on machines without Nix (Android root shells, embedded,
  CI containers, wasm). Also when you want a CLI with stable error codes and JSON diagnostics that an agent or script can
  rely on, and when GPL-3.0 is acceptable.
- **Don't pick it** for anything involving derivations, store paths, nixpkgs packages or flakes. That is rejected by
  design. Don't rely on its "verified against nix" line either: it is 3 expressions and probably skipped in CI. If you
  need a library rather than a CLI, depend on snix-eval directly.

## Gaps

- I did not run anything. Whether the nix cross-check test ever executes in CI is ASSUMED-skipped (sandbox without
  `nix`), not confirmed from logs.
- I did not fetch the homepage (https://lialh4qwq.github.io/tsnix/). The repo `docs/` it is built from was used instead.
- snix-eval's own conformance at rev `f393b22a` is out of scope here. See the #16 snix entry.
- Whether `nixpkgs.lib` evaluates under `tsnix --io local`: not found, not tested.
