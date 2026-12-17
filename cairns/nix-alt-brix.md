+++
name = "nix-alt-brix"
description = "brix -- reimpl (client), last commit 2026-12-07: \"bug-for-bug compatible implementation of the Nix language and evaluator… Largely only works on flakes\". It replaces \"Nix's 'user land'… doesn't repla"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl-client"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# brix

class: reimpl (client) | report status: active | runnable CLI: yes (`brix`) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:43Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T19:39:41Z", "last_commit": "2026-12-07T19:39:25Z", "default_branch": "main", "stars": 4, "fork_of": null, "license": "LGPL-2.1"}`

## discovery report entry

- **URLs:** https://github.com/j-baker/brix, Discourse https://discourse.nixos.org/t/brix-a-fast-rewrite-of-the-nix-language-and-evaluator/81165
- **Language / license:** Rust, LGPL-2.1.
- **Status:** active. Last commit 2026-12-07 "Fix determinate nix" (GH API).
- **What:** "bug-for-bug compatible implementation of the Nix language and evaluator… Largely only works on flakes". It replaces "Nix's 'user land'… doesn't replace any of the Nix daemon". Store-free evaluation. LLM-written, disclosed.
- **Install:** NixOS / nix-darwin / system-manager / Home Manager modules (README).

## deep dive (23-brix.md, subagent report, URL per claim)

# 23. brix

All facts were fetched on 2026-12-08 UTC through `gh api`, raw.githubusercontent.com and the Discourse JSON API. Labels: **MEASURED** means test or benchmark output exists. **SELF-REPORTED** means it is only in prose. **CONFIRMED** means I checked it this session.

## 1. What it is, who runs it, why

- Repo: https://github.com/j-baker/brix. It has no GitHub description.
- Maintainer: James Baker (`j-baker`, Discourse `jbaker`), the only contributor, with 20 commits (`gh api repos/j-baker/brix/contributors`).
- From the README (https://github.com/j-baker/brix/blob/main/README.md):
  > "A bug-for-bug compatible implementation of the Nix language and evaluator, written in Rust. Largely only works on flakes."
  > "Every line of the repository except the readme was written by LLMs, guided by humans (Claude Fable 5.1, 5.2, Claude Opus 5.5, and GPT 6 Astra)."
  > "Brix replaces most of Nix's 'user land' … It doesn't replace any of the Nix daemon".
- Motivations, from the README:
  - "Better compatibility with enterprise anti-virus" (file-open-heavy evaluation is slow under AV interception; "waiting for up to 15 minutes to simply pull in a new version of nixpkgs")
  - "Store-free Nix evaluation"
  - running Nix in a sandbox or WASM for CI trust
  - precompiling flake inputs
  - "Wanting to see if LLMs are able to recreate something like Nix … Claude couldn't do it in January or May. Now it can."
- Its own outlook: "This project expects to maybe just die, to ideally influence some of the ideas in Nix, to be a high quality testbed, not a foundation."
- Discourse announcement, 2026-11-12, by jbaker (https://discourse.nixos.org/t/81165): "Passes all the Nix tests, plus fuzz tests and a variety of own tests." "Across the board 1.5-4x faster than Nix, Determinate Nix, and Lix on practical projects." "It's almost exclusively written by LLMs".

## 2. Architecture

From docs/ARCHITECTURE.md (https://github.com/j-baker/brix/blob/main/docs/ARCHITECTURE.md):
- Language: Rust, in a crate workspace:
  - `brix-syntax`, `brix-eval`, `brix-gc`, `brix-alloc`
  - `brix-store` (virtual store)
  - `brix-flake`
  - `brix-daemon` ("Nix worker-protocol client (unix socket, ssh-ng)")
  - `brix`, `brix-cli`
  - separate `*-parallel` crates
- Reference implementation: **Determinate Nix 3.24.1 (Nix 2.35.3)**. "When the Nix manual and the C++ source disagree, the source wins: brix matches what `nix` *does*."
- Evaluator: from scratch. It "pre-pars[es] the Nix files into a simplified bytecode" (jbaker on Discourse) and can compile flake inputs (`brix flake compile`, `--compiled-input`).
- Store: **a virtual store, nothing written to disk.** "'adding a path to the store' means computing its NAR hash and store path and remembering where its content came from". It realises builds "by delegating to a pre-existing Nix daemon over the worker protocol (unix socket or `ssh-ng`)".
- Not implemented: "no store database, no garbage collection, no substitution logic, no `nix copy`-style store management".
- Goal 2: "Flakes with pure evaluation only. No `NIX_PATH`, no `--impure`, no channels, no `nix-env`."
- Native commands:
  - `eval`, `build`, `run`, `shell`, `develop`, `print-dev-env`
  - `fmt`, `formatter run/build`, `bundle`
  - `path-info`, `search`, `derivation show/add`, `hash`, `help`, `help-stores`
  - flake `metadata/info/show/lock/update/check/prefetch/prefetch-inputs/init/new/compile`
- Everything else (`repl`, `log`, `why-depends`, `profile`, `store`, `registry`, …) is exec'd to the real `nix` named by `BRIX_DELEGATE_NIX`.
- Parallelism (docs/PARALLEL_EVALUATION.md): only `brix flake check` evaluates "independent schema leaves on several OS workers". "Other commands always use the serial evaluator."
  - KNOWN_DEVIATIONS.md says brix "always evaluates on one thread", which is inconsistent with PARALLEL_EVALUATION.md.
  - The README benchmark has a "Brix (parallel)" column.
- WASM: the core crates are "wasm-clean" (`scripts/check-wasm.sh`, docs/WASM_PLAN.md). On Discourse, a third party ran it in-browser at nix.land.

## 3. Install / use (copied)

NixOS, nix-darwin, System Manager and Home Manager modules (README "Using brix as `nix`"):
```nix
{ pkgs, inputs, ... }:
{
  imports = [ inputs.brix.nixosModules.default ]; # Choose from the table above.

  programs.brix = {
    enable = true;
    fallbackPackage = pkgs.nix; # Or pkgs.lix, or another Nix package.
  };
}
```
- Module names: `inputs.brix.nixosModules.default`, `darwinModules.default`, `systemManagerModules.default` and `homeManagerModules.default`.
- "The module installs that package with only `bin/nix` replaced by a wrapper running brix."
- "The combined package is … also assigned to `nix.package`."

Bypass:
```sh
BRIX_USE_NIX=1 nix eval --expr '1 + 1'
```

Build:
```
nix build .#brix-pgo-bolt
nix develop
cargo test --workspace
scripts/test-all.sh
nix flake check
```

Other channels:
- FlakeHub: every main push is published by `.github/workflows/flakehub-publish-rolling.yml`, and https://flakehub.com/flake/j-baker/brix returns HTTP 200.
- nixpkgs: none (`pkgs/by-name/br/brix/package.nix` 404).
- Releases: none. The version is "brix 0.1.0, compatible with Nix 2.35.3" per iets's `bench/results/env.txt`.
- Platforms: the flake supports x86_64-linux and aarch64-linux (`flake.nix` `systems`). The README benchmark and anti-virus motivation are Mac-focused, but Darwin builds are mentioned only for the regular, non-PGO package.

## 4. Compatibility with CppNix: measured vs self-reported

**Claim: "bug-for-bug compatible" and "Passes all the Nix tests" (Discourse).** This is SELF-REPORTED. What exists:

**Language corpus test (code exists; not run in CI, see below).**
- `crates/brix-eval/tests/lang_corpus.rs` runs Nix's `tests/functional/lang` from the Determinate nix-src input byte-for-byte, "the way `lang.sh` runs it".
- The `ALLOWLIST` has 7 entries: 2 toml11-specific error texts, plus impure, `-I` and `--arg` cases.
- 4 `EXPECTED_FAILURES` (unsupported `-I`, `--arg`, `--impure` flags), pinned so that stale entries fail.
- So "passes all the Nix tests" means the language corpus minus impure-flag cases.

**Differential tests against the real `nix` binary.** `differential.rs`, `fuzz_differential.rs`, `managed_differential.rs`; the oracle is Determinate Nix v3.24.1 (`flake.nix` `nix-src` input).

**nixpkgs tests (`#[ignore]`d, "run by hand").**
- `crates/brix-eval/tests/nixpkgs.rs` compares:
  - `lib.version`
  - `hello.drvPath`
  - **a fixed list of 39 package drvPaths**
  - one minimal NixOS `toplevel.drvPath`
  - an unfree refusal
- **There is no whole-nixpkgs differential.** The README says ignored tests like "whole-nixpkgs runs" are "run by hand with `cargo test -- --ignored <name>`", and I found no committed result.

**What CI runs (CONFIRMED).**
- `.github/workflows/check.yaml` runs on a Trustless build runner: `nix build .#checks.x86_64-linux.canBuild .#checks.x86_64-linux.devShell`.
- `canBuild = built.brix`, which is just the package (`flake.nix` line 149).
- The `tests`, `gated-tests` and `modules` checks are defined in the flake **but are not in the CI command**. Per nix/package.nix, crate2nix runs tests in a separate derivation.
- **No test suite runs in CI.** Test results depend on the author running `nix flake check` or `scripts/test-all.sh` locally, and no results are committed.
- CI history: 38 runs. On 2026-12-07 four consecutive "Run checks" runs failed, then the last one (2b9e18f7, "Fix determinate nix") succeeded (`gh api repos/j-baker/brix/actions/runs`).

**Known deviations.**
- `crates/brix-eval/KNOWN_DEVIATIONS.md` lists them. Examples:
  - The regex crate is leftmost-first where POSIX is leftmost-longest. `builtins.split "(a|ab)" "abc"` differs.
  - Lazy-trees random paths are not reproduced.
  - Parallel-eval error traces differ.
- Plus the structural ones: no impure eval, no `NIX_PATH`, no channels, no `nix-env`.

**Performance claim: "1.5-4x faster" (Discourse); README table, e.g. "Developer's NixOS configuration".**

| Implementation | Wall s / CPU s |
|---|---|
| Nix | 9.071 / 15.57 |
| Determinate (parallel) | 6.802 / 14.08 |
| Brix (serial) | 4.982 / 5.13 |

- **SELF-REPORTED.** There is no hardware, no Nix versions, no run count and no script.
- Two of the workloads are private (the developer's NixOS config and a "large personal project"). On that personal project, "Nix and Lix are listed as unknown … because they error for a presently unknown reason".
- I found no benchmark harness in the repo beyond `crates/*/benches/*.rs` (Criterion micro-benches).
- **Independent measurement:** iets's benchmark of 2026-12-05 (https://github.com/numtide/iets/blob/main/bench/results/nixos-plasma.md; pins in https://github.com/numtide/iets/blob/main/bench/results/env.txt) measured brix 0.1.0 (1b2852d8, pgo-bolt) against nix 2.36.0 with hyperfine:

| Workload | brix vs nix 2.36.0 | Times (s) |
|---|---|---|
| nixos-plasma | 25.7% faster (1.35x) | 2.576 vs 3.467 |
| nixos-minimal | 13.3% faster | |
| nixos-server cold | 15.6% faster | |

  That is far below "1.5-4x" on those workloads. Note that brix was run in pure mode with a path-substituted copy of the workload (`bench/run.nu`).

## 5. Features, limitations, maintenance

**Features.**
- Store-free or virtual-store evaluation.
- Compiled flake inputs.
- PGO+BOLT build.
- FlakeHub private-flake login (`brix flakehub login`).
- Modules that swap only `bin/nix` with a fallback Nix.
- WASM-compilable core.

**Limitations.**
- "Largely only works on flakes".
- Pure eval only.
- No daemon or store management.
- Many commands delegate to the real `nix`, so you still need one: the module installs `fallbackPackage`.
- The FlakeHub binary cache is not supported (README).

**Maintenance.**

| Metric | Value | Source |
|---|---|---|
| Created | 2026-11-12 | API |
| First commit | "Initial public commit of brix", 2026-11-12 | API |
| Last push | 2026-12-07 ("Fix determinate nix") | API |
| Commits | 20 | Link header |
| Contributors | 1 | API |
| Stars / forks | 4 / 0 | API |
| Issues / PRs | 0 / 0, ever | `search/issues` |

- The history before the public import is not visible: there are 20 coarse commits, for example "updates" and "more performance improvements for brix".
- The commit titled "remove remaining tests" (2026-11-14) actually **adds** `nix/tests/gated.nix` (+635/−47). The commit message is misleading.

## 6. License

LGPL-2.1-or-later (README "License"; GitHub API `LGPL-2.1`).

## 7. When to pick it / when not

**Pick it when:**
- You are flake-only and pure-eval-only on Linux, and want a `nix` front end that evaluates without materialising inputs into `/nix/store`.
- You are on anti-virus-encumbered machines where file-open cost dominates (its stated use case; the magnitude is SELF-REPORTED).
- You want a WASM-embeddable evaluator.

The module design (swap only `bin/nix`, keep a fallback, `BRIX_USE_NIX=1` escape hatch) makes it easy to try and back out.

**Do not pick it when:**
- You need impure eval, `NIX_PATH` or channels.
- You need any verified evidence. No tests run in CI, no results are committed, there is no whole-nixpkgs differential, and the speed claims are unsourced.
- You need long-term maintenance: one author, 20 commits, and "This project expects to maybe just die".
- The independent iets benchmark (1.13–1.35x faster than nix) and brix's own "1.5-4x" disagree on the workloads you care about. That mismatch alone rules it out if speed is your reason.

## Gaps

- I did not run or see any brix test output. Whether `nix flake check` passes is UNKNOWN.
- I did not look for the Trustless build-action logs.
- I did not verify the Darwin support status beyond the flake's `systems` list (Linux only).
- I did not read the fuzz-differential scope or the `managed_differential.rs` details.
- I did not resolve the inconsistency between KNOWN_DEVIATIONS ("always evaluates on one thread") and PARALLEL_EVALUATION.md (parallel `flake check`); it may just be a stale doc.
