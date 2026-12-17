+++
name = "nix-alt-jix"
description = "jix -- reimpl (eval + CLI), last commit 2026-12-07: \"drop-in Nix evaluator and flake-native CLI… reuses your existing local or remote nix-daemon\". Claims 100% drvPath/outPath parity vs Nix 2.34.9 on its"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl-eval-cli"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# jix

class: reimpl (eval + CLI) | report status: active | runnable CLI: yes (`jix`) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:44Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T22:22:39Z", "last_commit": "2026-12-07T22:22:38Z", "default_branch": "main", "stars": 0, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/jpetrucciani/jix
- **Language / license:** Rust, MIT.
- **Status:** active. Last commit 2026-12-07 "release: v0.1.3" (GH API).
- **What:** "drop-in Nix evaluator and flake-native CLI… reuses your existing local or remote nix-daemon". Claims 100% drvPath/outPath parity vs Nix 2.34.9 on its tests and 498/498 Lix+Snix lang tests (README). Installs via `nix run github:jpetrucciani/jix`.

## deep dive (25-jix.md, subagent report, URL per claim)

# 25. jix (jpetrucciani) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `d690ea8c` "release: v0.1.3" (2026-12-07T22:22Z), `gh api repos/jpetrucciani/jix/commits`.

## 1. What it is, who runs it, why

- "`jix` is a high-performance, drop-in Nix evaluator and flake-native CLI written in Rust with **100% binary-cache hash
  parity** (`drvPath` and `outPath` match upstream Nix bit-for-bit). It reuses your existing local or remote
  `nix-daemon` (`unix://` and `ssh-ng://`), enables `flakes` and `nix-command` by default, and adds modern daily-driver
  superpowers that upstream Nix doesn't have." (https://github.com/jpetrucciani/jix/blob/main/README.md)
- Why: "**J**acobi's **J**IT / **J**iffy N**ix** — built to make Nix evaluation finish in a jiffy." (README)
- Who: jacobi petrucciani (`jpetrucciani`), the only contributor with 6 commits (`gh api repos/jpetrucciani/jix/contributors`).
  It is also packaged in his personal flake `github:jpetrucciani/nix` (README).
- **Age: the repo was created 2026-12-07T05:41Z, the day of this research** (`gh api repos/jpetrucciani/jix` ->
  `created_at`).
  - The whole history is 6 commits, all on 2026-12-07: "init", "add tab completions", "release: v0.1.2", "fix readme
    rows", "fix(ci)", "release: v0.1.3".
  - The CHANGELOG dates v0.1.0 and v0.1.1 to 2026-12-06, before the repo existed on GitHub.
  - About 1.8 MB of Rust landed essentially in "init" (sum of `.rs` blob sizes from `gh api
    repos/jpetrucciani/jix/git/trees/main?recursive=1`).
  - 0 stars, 0 forks.
- AI disclosure: no `Co-Authored-By` or AI trailers in the 6 commits. Whether it was LLM-written is **UNKNOWN**. The
  volume of code per day is the only hint, and that hint is ASSUMED.

## 2. Architecture

jix reimplements the **evaluator and most of the user-facing CLI**. It is a **client** of an existing `nix-daemon` for
store writes and builds. It is not a daemon or builder itself; the `jix daemon`/`jixd` is a warm *evaluator* server, not
a store daemon. From the README:

- Speaks "native Nix worker protocol 1.35 (`0x0123`)" over Unix sockets and `ssh-ng://`.
- Uses `wopQueryPathInfo` to look up NAR hashes of existing paths.

Crates (README "Architecture"):

| crate | purpose (their words, abridged) |
|---|---|
| `jix-arena` | bump allocator, string interner ("Audited `unsafe`") |
| `jix-value` | "8-byte NaN-boxed `Value`, SoA `AttrSet`, single-word atomic lock-free `Thunk`" |
| `jix-syntax` | lexer + recursive-descent parser, `forbid(unsafe_code)` |
| `jix-ir` | register bytecode compiler, strictness analysis, cache codec |
| `jix-cache` | VFS tracer, lock-free L2 cache, `redb` L1.5 store |
| `jix-jit` | optional Cranelift JIT (`--features jit`) |
| `jix-vm` | VM, "100+ builtins", flakes, nix-daemon client, ATerm differ, profiler |
| `jix-cli` | CLI, direnv, `jixd`, `cache-status`, `eval-jobs`, `repl`, `lsp` |

Other design points:

- **Parallel thunk forcing** via `rayon`. **Persistent evaluation caches**: L2 is lock-free, L1.5 is `redb`, and both
  are keyed by VFS-traced file reads (`docs/BENCHMARKS.md`, `docs/VERIFICATION.md`).
- **TLA+ models** for the thunk state machine and the eval cache: `tla/ThunkForce.tla`, `tla/EvalCache.tla`, plus
  "Broken" variant configs used as mutation kills (tree listing; `docs/VERIFICATION.md`).
- Bundled extras on top of the evaluator:
  - a **direnv** replacement (`use jix`), `jix rebuild` (NixOS switch, `--target-host`), `diff-closures`, `gc --analyze`,
    `search`, `why-depends`, `size`, `lint`, `lsp`, `repl` with a debugger, `watch`, `eval-jobs`, `cache-status`
    (README sections 1-13);
  - a "live `nom`-style build TUI" (CHANGELOG 0.1.2).

## 3. Install / use

Copied from the README:

```bash
nix run github:jpetrucciani/jix -- --help
nix profile install github:jpetrucciani/jix
# flake input: inputs.jix.url = "github:jpetrucciani/jix";  -> jix.packages.${system}.default / jix.overlays.default
nix run github:jpetrucciani/nix#jix -- --help
cargo build --release -p jix-cli --features jit
```

- direnv: `jix direnv-rc > ~/.config/direnv/lib/jix.sh`, then `use jix` in `.envrc`. Or set `JIX_OVERRIDE_DIRENV=1` to
  hijack `use nix`/`use flake` (README section 1).
- Config precedence: "`/etc/nix/nix.conf` → `~/.config/nix/nix.conf` → `NIX_CONFIG` → `/etc/nix/jix.conf` →
  `~/.config/jix/jix.conf` → `NIX_REMOTE` / `JIX_CACHE_DIR`" (README section 13).
- Flake (`flake.nix`, fetched): `rustPlatform.buildRustPackage` with `--features jit` and **`doCheck = false`**. The
  comment there says the "Differential & E2E tests invoke nix-instantiate; run in dev/CI instead of sandboxed build".
  The flake input is `nixpkgs/nixos-unstable`.
- Not in nixpkgs: `pkgs/by-name/ji/jix/package.nix` returns 404 on nixpkgs master. GitHub releases v0.1.2 and v0.1.3
  have **0 assets** (`gh api repos/jpetrucciani/jix/releases`).

## 4. Compatibility with CppNix

### What CI actually runs (MEASURED: run `47933393039` / `47933392367`, both `success` on `d690ea8c`)

`.github/workflows/ci.yml`: a Rust job (fmt, clippy, `cargo test --workspace`, `cargo test -p jix-cli --test
e2e_suites`) and a Nix job (`nix build .#default`, LSP smoke test, `nix develop -c cargo test -p jix-cli --test
differential`).

From the CI log of the latest run (`gh run view 47933393039 -R jpetrucciani/jix --log`):

- `differential` test result: "ok. 9 passed; 0 failed". The tests are `differential_derivation_hashes`,
  `differential_builtins`, `differential_error_cases`, and others.
- The Nix job installed Determinate Nix ("Installing Determinate Nix using the --determinate flag"). The dev shell pulls
  `nix-*-2.35.6` from nixpkgs. So the CI oracle `nix-instantiate` is **CppNix 2.35.6 from the devShell** (ASSUMED that
  the devShell's `nix` comes first on PATH, since the devShell lists `nix` in `packages`).
- `e2e_snix_nix_tests_conformance`, `e2e_snix_tvix_tests_conformance` and `e2e_lix_functional2_lang_conformance` all
  "ok".

### How strong those tests are (read from source)

`crates/jix-cli/tests/e2e_suites.rs` (https://github.com/jpetrucciani/jix/blob/main/crates/jix-cli/tests/e2e_suites.rs):

- **`eval-fail` and `parse-fail` cases count as passed if jix produces *any* error.** The expected `.err.exp` text is
  never compared. Only `eval-okay` output is compared exactly.
- Cases with flags (`--xml`, `--show-trace`, `--arg`, `--restrict-eval`, `--extra-experimental-features`, ...) are
  **skipped**, not failed.
- 10 Lix cases are in a hard-coded `known_unsupported` skip list: `builtins.pathExists`, `readDir`, `readFileType`,
  `search-path`, `toJSON/in-invalid-utf8`, `eq/in-pointer-equality`, `floor-ceil-out-of-range`, `line-endings-crlf`, and
  others. One snix test is skipped as a "known divergence" (`replaceStrings` laziness).
- Floors asserted: `>= 85` snix nix_tests, `>= 205` snix_tests, `>= 180` Lix. They sum to 470.
- The README's "**498 / 498**" therefore means 498 non-skipped cases passed under these rules. The exact per-suite counts
  are printed with `eprintln!` and are not visible in the captured CI output, so **498 is SELF-REPORTED**.
- The corpus is vendored and pinned (`tests/e2e/README.md`):
  - Lix `tests/functional2/lang/` at `517446994e06...`;
  - snix `snix/eval/src/tests/{snix_tests,nix_tests}/` at `3d654fce02a8...`.
- **It is not CppNix's own `tests/functional/lang` suite.**

`crates/jix-cli/tests/differential.rs`:

- It compares `nix-instantiate --eval --strict -E` stdout with jix for about a hundred inline expressions. If both
  error, that counts as a match, and the error text isn't compared (`(Err(_), Err(_)) => {}`).
- Derivation hash parity in CI is **two synthetic derivations**: one standalone, plus a two-node DAG. Both use
  `/bin/sh`.
- The nixpkgs checks are wrapped in `if std::path::Path::new("/etc/nixpkgs-path/lib").exists()`. Those are the "Full
  621-derivation nixpkgs ... `hello.outPath` & `hello.drvPath`" check, `lib` and `evalModules`. **On the GitHub Ubuntu
  runner that path almost certainly doesn't exist, so the nixpkgs parity check does not run in CI** (ASSUMED; the log
  shows the test passing but can't show the skipped branch).

### Claims vs evidence

| claim | status |
|---|---|
| "100% identical `drvPath` & `outPath`" | **SELF-REPORTED** for real nixpkgs/NixOS. **MEASURED in CI** only for 2 synthetic derivations. |
| "Full NixOS System Parity ... verified on a 18,425-derivation `...toplevel.drvPath`" (CHANGELOG 0.1.2) | **SELF-REPORTED**. Their host `voyager`, no artifact. |
| "21/21 bit-for-bit identical `outPath`" on the `jpetrucciani/nix` targets (README) | **SELF-REPORTED** |
| 498/498 Lix+Snix lang tests | **Partly MEASURED** (CI green). The pass criterion is weak: error text isn't compared, and flagged cases are skipped. |
| Differential tests against `nix-instantiate` | **MEASURED** (CI green, 9 tests), on a small inline corpus |

## 5. Performance (claims vs raw data)

- `docs/BENCHMARKS.md`: baseline is "`nix-instantiate --eval --strict` (`Nix 2.34.9`)" on x86_64 Linux. Method is "1
  warmup + 5 timed runs, reporting median", via `scripts/bench.py`, and each run asserts output equivalence. CppNix tag
  `2.34.9` exists (`gh api repos/NixOS/nix/tags`).
- Raw JSON per "generation" is committed in `benchmarks/*.json`. Example from `gen5_cold.json`: `nixpkgs-hello-outPath`
  Nix 186.52 ms vs jix 139.4 ms (1.34x), `match: true`; `fib-25` 42.32 vs 1.81 ms. **MEASURED by the author on their
  box**: 5 runs, no variance reported, host not recorded in the JSON.
- The big README table has no committed raw data. It covers `getFlake` 10x, `hello` 4.64x cold, NixOS `voyager` 2.39x
  cold, and 380x-7,935x with `--cache`. **SELF-REPORTED.**
  - The `--cache`/`--daemon` columns measure cache hits and a warm resident process. They are not comparable to a cold
    `nix eval`.
- **Internal inconsistency:** CHANGELOG 0.1.3 says voyager went "4.84 s → 4.29 s, 3.35× faster than Nix 2.34.9". The
  README table gives Nix 10,156.6 ms vs jix 4,258.3 ms (2.39x). 10.16 / 4.29 = 2.37, so the "3.35x" figure doesn't
  follow from their own numbers.

## 6. Features, limitations, maintenance

- Features: see section 2. The feature surface is enormous for a 1-day-old public repo (LSP, NixOS rebuild with
  `--target-host`, GC analyzer, direnv, eval-jobs).
- Limitations: none are documented. The README has no limitations or divergences section, and the only divergences
  named are the skip lists in `e2e_suites.rs`.
- Things that are a risk because they're new:
  - `jix rebuild switch` drives `switch-to-configuration` (README section 12).
  - `jix gc` prunes generations (`--keep-generations`, `--older-than`).
  - `JIX_OVERRIDE_DIRENV=1` hijacks `use nix`.
- Maintenance:
  - 6 commits, 1 contributor, 0 issues, 0 PRs (`gh api repos/jpetrucciani/jix/issues?state=all` returned none).
  - Tags v0.1.0 to v0.1.3. CI is green on HEAD; the 2 runs before `fix(ci)` failed (`gh api
    repos/jpetrucciani/jix/actions/runs`).
  - There is no track record yet.

## 7. License

MIT (`gh api repos/jpetrucciani/jix` -> `MIT`, `LICENSE`). The vendored test corpora keep their own licenses: the Lix
tests ship `tests/e2e/lix-lang/COPYING` (LGPL-2.1), and the snix tests are stated as "LGPL-2.1-only / MIT / Apache-2.0"
(`tests/e2e/README.md`).

## When to pick it / when not

- **Pick it** to experiment with a fast warm-cache dev-env loop (`use jix || use nix`, with a clean fallback) or to look
  at a feature-rich evaluator CLI. Its CI is real and green.
- **Don't pick it** for anything that touches a live system yet: `rebuild switch`, `gc` pruning, remote deploys.
  - Repo age is under one day.
  - Single author, no issues filed, no limitations documented.
  - The nixpkgs/NixOS hash-parity claim is not checked in CI.
  - The conformance pass criterion ignores error text.
  - One headline speedup number contradicts the author's own table.
  - Re-check in a few months.

## Gaps

- I couldn't see the exact e2e pass counts (498) in the CI log, because the per-suite `eprintln!` lines are not shown
  for passing tests.
- I didn't verify whether `/etc/nixpkgs-path` exists on the GitHub runner (ASSUMED absent).
- The `scripts/bench.py` host/CPU for `benchmarks/*.json` is not recorded. Not found.
- Nothing about jix turned up on the NixOS Discourse (searched `jix`, posts after 2026-01-01, via
  https://discourse.nixos.org/search.json).
- The TLA+ models were not checked (I didn't run TLC).
