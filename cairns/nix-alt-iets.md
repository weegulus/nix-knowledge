+++
name = "nix-alt-iets"
description = "iets -- reimpl (client), last commit 2026-12-07: \"a re-implementation of the Nix client in Rust\". \"mostly, but not fully compatible with Nix\". Self-described \"LLM-ware\"."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl-client"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# iets

class: reimpl (client) | report status: active | runnable CLI: yes (`iets`, multi-call) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:41Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T22:40:20Z", "last_commit": "2026-12-07T22:32:02Z", "default_branch": "main", "stars": 312, "fork_of": null, "license": "LGPL-2.1"}`

## discovery report entry

- **URL:** https://github.com/numtide/iets
- **Language / license:** Rust, LGPL-2.1.
- **Status:** active. Last commit 2026-12-07 (GH API).
- **Maintainer / backer:** zimbatm, numtide.
- **What:** "a re-implementation of the Nix client in Rust". "mostly, but not fully compatible with Nix". Self-described "LLM-ware".
  - No nix-daemon and no store of its own. Builds go to a daemon or remote builder (ssh-ng, grpc).
  - Multi-call (`nix`, `nix-build`, `nix-instantiate`), with fallback to the real nix.
- **Claimed speed:** 2-2.7x faster than Nix 2.36.0 on one core (README Benchmarks).
- **Discourse:** https://discourse.nixos.org/t/iets-fast-nix-evaluator-and-remote-build-client-in-rust-llm-ware/80624

## regrounded against the source (overrides the reports below where they disagree)

- 2026-12-07: `nix eval nixpkgs#iets.version` on the pin this reference was generated from fails (no such attribute; suggestions ets, aefs, ants, ats, bats). The deep dive's 'in nixpkgs, init 2026-12-03' refers to nixpkgs master, not the pin this reference was generated from.

## deep dive (21-iets.md, subagent report, URL per claim)

# 21. iets

All facts were fetched on 2026-12-08 UTC through `gh api`, raw.githubusercontent.com, the Discourse JSON API, the crates.io API and the nixbot.numtide.com pages. Labels: **MEASURED** means test or benchmark output exists. **SELF-REPORTED** means it is only in prose. **CONFIRMED** means I checked it this session.

## 1. What it is, who runs it, why

- Repo: https://github.com/numtide/iets. Description: "Fast Nix evaluator and remote-build client in Rust" (`gh api repos/numtide/iets`).
- Maintainer: zimbatm, under the numtide org. The README says "Maintainer: [zimbatm]".
- Top contributors by commits (`gh api repos/numtide/iets/contributors`):
  - zimbatm 1138
  - ConnorBaker 686
  - Mic92 487
  - 21 more, including dependabot
- From the README (https://github.com/numtide/iets/blob/main/README.md):
  > "iets is a re-implementation of the Nix client in Rust. Its design comes from more than a decade of use of the language, and from how the community and customers use it."
  > "iets is mostly, but not fully compatible with Nix. It also explores new ideas, and tries to reduce the number of tools you need to use Nix every day."
- Mission, from ARCHITECTURE.md (https://github.com/numtide/iets/blob/main/ARCHITECTURE.md):
  > "Compress the Nix stack. A Nix user today assembles a working setup from a dozen helper tools … iets supplies the capability or the default, so the tool is no longer needed".
- LLM disclosure (README, "Project status / LLM-ware"):
  > "This project is LLM-ware." "the insides of the project are not 100% understood by me … there could be gaping holes the LLM pretended was fine".
  > "`./docs` is LLM-generated".
  - Discourse announcement, by phaer, 2026-10-19: "almost all code in there is llm-generated" (https://discourse.nixos.org/t/80624).

## 2. Architecture

- Language: Rust, in one crate ("One crate, modules by phase", ARCHITECTURE.md).
- Evaluator: from scratch ("a from-scratch Nix language evaluator in Rust", ARCHITECTURE.md).
  - Pipeline: lexer/parser → AST → `compile` → IR → `eval`, which builds a lazy graph.
  - It has explicit non-goals, including "a bytecode VM".
  - Parallel forcing uses `--workers N`.
- Store: **none of its own.** "It writes no store of its own: builds go to a Nix daemon or to a nix-grpc-store service" (ARCHITECTURE.md).
  - Non-goals: "Local store writes, local builds, a builder daemon of our own, unlocked flakes (registries, `nix flake lock`), a Mercurial fetcher, a REPL, a debugger".
- Daemon protocol: client side only. It talks to a nix-daemon, to `ssh-ng://`, or to `grpc://` via Mic92/nix-grpc-store (README "No local store needed").
- CLI: multi-call. "Call it as `nix`, `nix-build`, `nix-shell` or `nix-instantiate` and it behaves like that command. Whatever it doesn't implement goes to the real `nix`" (README).
- It replaces several helper tools with native commands (README examples):
  - nix-fast-build
  - nix-eval-jobs (`iets eval-jobs`)
  - nix-diff and nvd (`iets diff`)
  - nurl / nix-prefetch (`iets prefetch`)
  - nix-direnv (`iets print-dev-env --gc-root`)
- A file-read tracing eval cache works for non-flake evals too (README "Eval caching everywhere").
- Builds cross to riscv64 and to WASI (flake checks `cross-riscv64` and `cross-wasi` in nix/checks.nix). There is also a Windows CI workflow (`.github/workflows/windows.yml`).

## 3. Install / use (copied)

From the README:
```sh
nix run github:numtide/iets -- version    # run it once
nix profile add github:numtide/iets       # keep it on your PATH
nix build github:numtide/iets#static      # one static binary
```
NixOS: "import `nixosModules.default` and set `iets.classic.enable = true`. That puts the classic mode commands (`nix-build`, `nix-shell`, ...) ahead of `nix` in your path." (README)

Binary cache (README):
```nix
nix.settings = {
  extra-substituters = [ "https://cache.numtide.com" ];
  extra-trusted-public-keys = [ "niks3.numtide.com-1:DTx8wZduET09hRmMtKdQDxNNthLQETkc/yaX7M4qK0g=" ];
};
```

Static binary, from the v0.4.0 release notes (https://github.com/numtide/iets/releases/tag/v0.4.0):
```sh
curl -Lo iets https://github.com/numtide/iets/releases/download/v0.4.0/iets-0.4.0-x86_64-linux
chmod +x iets
./iets version
```

Other channels:
- **nixpkgs: yes, as of this week.** `pkgs/by-name/ie/iets/package.nix` exists on nixpkgs master at version 0.4.1. nixpkgs commits: "iets: init at 0.3.0" on 2026-12-03 and "iets: 0.3.0 -> 0.4.1" on 2026-12-07 (`gh api repos/NixOS/nixpkgs/commits?path=pkgs/by-name/ie/iets`). **This corrects the discovery report's "nixpkgs: no".**
- crates.io: `cargo install iets`. The crate is 0.4.1, created 2026-12-07 (crates.io API).
- Releases: v0.1.0 2026-10-11, v0.2.0 2026-10-22, v0.3.0 2026-12-02, v0.4.0 2026-12-07, v0.4.1 2026-12-07 (`gh api repos/numtide/iets/releases`).

## 4. Compatibility with CppNix: measured vs self-reported

**Reference target:** Nix 2.36.0. "iets now tracks Nix 2.36.0 instead of 2.34.8" (v0.4.0 notes, and docs/reference/divergences.md).

**1. Whole-nixpkgs drvPath differential in CI (MEASURED, CONFIRMED).**
- `checks.<system>.nixpkgs-eval` in nix/checks.nix runs `tests/nixpkgs_eval.rs`.
- It compares `iets nix-eval-jobs` against real `nix-eval-jobs` for every nixpkgs attribute: the drvPath, or the fact that it errors.
- It asserts `differ.is_empty() && ours.len() == theirs.len()`. **Zero allowed divergence**, with no allowlist.
- The nixpkgs used is the flake's locked nixpkgs (`path`).
- CI evidence: the nixbot (numtide's buildbot) page for build 3027 on main `be6a2f93` lists `checks.x86_64-linux.nixpkgs-eval` and `checks.aarch64-linux.nixpkgs-eval` under "succeeded attributes" (https://nixbot.numtide.com/repos/github/numtide/iets/builds/3027/attrs?group=succeeded).
- Recent PRs #838–#840 each report "70 attributes built" in the `nixbot/nix-build` check-run.
- Caveat: "succeeded" may be a cache hit. I did not open the build log to see attribute counts.

**2. nix-conformance suite (MEASURED in CI, with a known-fail list).**
- `checks.<system>.conformance` runs numtide/nix-conformance. Its expected answers come from Nix 2.36.0. It covers the language, NAR, `.drv`, flake lock and the client side of the daemon protocol (https://github.com/numtide/nix-conformance README).
- **Independence caveat:** nix-conformance is also a numtide repo.
- `fuzz/conformance-known` lists the cases iets fails on purpose: 50 lines including comments. Categories:
  - NUL bytes outside strings
  - non-UTF-8 derivation bytes
  - git-hash or impure `.drv` shapes
  - a non-attrset `flake.nix`
  - daemon protocol connect at 1.18/1.32/1.34
  - TOML datetimes
- That check also passed in build 3027 (succeeded attrs).

**3. Property-based differential.** `nix-pbt` (github:yorickvP/nix-pbt) is a CI input (`nix/ci/flake.nix`), and `package-nix-pbt` is in the succeeded attrs. I did not inspect its scope.

**4. repkgs whole-set parity (MEASURED once, reproducible recipe).**
- docs/reference/divergences.md, "How parity is checked": on 2026-10-10, at iets c7766f63 against nix-eval-jobs 2.35.2:

| System | Same drvPath (of 199) |
|---|---|
| x86_64-linux | 198 |
| aarch64-linux | 196 |
| riscv64-linux | 186 |

  The remaining packages fail on both with the same error.

**5. Documented divergences.**
- docs/reference/divergences.md has about 40 sections. Examples:
  - regex
  - fromTOML and fromJSON
  - `builtins.genericClosure`
  - parallel eval call-depth
  - network fetchers
  - IFD
  - flake references
  - daemon protocol versions
  - error text
- Notable from the divergences page:
  - "A program that fails only because it exceeds the maximum call depth (10000) in a sequential run can succeed in parallel."
  - Error text on stderr is not byte-compatible.

**Performance claim: "2-2.7x faster than Nix 2.36.0 on one core, 3.7-6.3x on four" (README).**
- How it was measured: `bench/run.nu` runs hyperfine (`--warmup 1 --runs 5` by default). Each evaluator does `--eval --strict` of a `.drvPath` for three NixOS configs: nixos-plasma, nixos-server and nixos-minimal (`bench/workloads/*.nix`). All eval caches are off.
- Raw results are committed in `bench/results/*.json` and `*.md`.
- Pins, from `bench/results/env.txt`:

| Pin | Value |
|---|---|
| Date | 2026-12-05 |
| CPU | AMD Ryzen 9 7950X3D, 32 cores |
| Nix | nix 2.36.0 |
| Lix | 2.95.2 |
| fix | 0.3.0 (commit e0c1f6d6) |
| brix | 0.1.0 (1b2852d8, pgo-bolt) |
| nixpkgs | 26.11 a831408e |

- Results (bench/results/nixos-plasma.md), warm:

| Evaluator | Time (s) | Change vs nix |
|---|---|---|
| nix | 3.467 | baseline |
| lix | 3.688 | slower |
| fix w1 | 4.145 | slower |
| fix w4 | 1.847 | faster |
| brix | 2.576 | faster |
| iets w1 | 1.284 | 2.7x faster |
| iets w4 | 0.554 | 6.3x faster |

  Cold nixos-server: iets w1 2.0x, w4 4.1x.
- Label: **MEASURED, raw data published, reproducible script.**
- Caveats:
  - The hyperfine run itself does not check that outputs are equal. Correctness of that drvPath relies on the separate nixpkgs-eval and conformance checks.
  - `fix` was measured at 0.3.0 from 2026-10-05. fix's own README benchmark (commit 07cd6f58, 2026-11-29) uses iets 0.2.0 and shows fix ahead. **Each project benchmarks the other at a stale version.**
  - The bench runs on one host named "agents", with load "1.61 1.44 3.00" recorded.
- There is also a PR-level bench workflow (`.github/workflows/bench.yml`). It compares the candidate against its base on "eval" and "outpaths" suites, and gates on output change via an `output-change` label.

## 5. Features, limitations, maintenance

**Features (README).**
- Self-fixing FOD hash bumps.
- Purity without flakes.
- Lints for impurity.
- A file-tracing eval cache.
- JSON on every command with stable exit codes, "Made for scripts and agents".
- Provenance-aware errors (experimental).
- IFD with parallel builds on up to eight builder connections (v0.4.0 notes).

**Limitations (README "Not supported (yet)").**
- "No nix-daemon, and no store of its own."
- "Flakes have to be local and locked. No registry refs like `nixpkgs#hello`, no remote roots like `github:NixOS/nixpkgs#hello`, and no `nix flake lock`."
- "No import-from-derivation (IFD) of a content-addressed or dynamic derivation."
- "`fetchurl` and `fetchTarball` need a `sha256`. No `hg` fetching".
- "Only a handful of `nix` subcommands are native. The rest run the real `nix`."
- "The library never frees memory, so don't embed it in a long-running program yet."

**Maintenance.**

| Metric | Value | Source |
|---|---|---|
| Created | 2026-09-16 | API |
| Last push | 2026-12-07 | API |
| Commits on main | 2435 | Link header |
| Contributors | 24 (incl. dependabot) | API |
| Stars / forks | 312 / 26 | API |
| Issues | 10 open, 34 total | `search/issues` |
| PRs | 69 open, 792 total | `search/issues` |

- Open issue example: #825 "nix-daemon replacement naming suggestion" (2026-12-05).
- CI: numtide's nixbot (buildbot-nix) builds every flake check on x86_64-linux, aarch64-linux and aarch64-darwin, about 70 attributes per PR. GitHub Actions handles Windows, the crates.io release and bench (`gh api .../commits/be6a2f93/check-runs`).
- 8263 GitHub Actions runs in total (`actions/runs` total_count).
- The Discourse thread is active. On 2026-12-07 Mic92 wrote: "iets is now also part of nixpkgs and can be installed with cargo install" (https://discourse.nixos.org/t/80624).

## 6. License

- LGPL-2.1-or-later. The README says "LGPL-2.1-or-later, like Nix (see COPYING)", and the GitHub API reports `LGPL-2.1`.
- Files copied from Nix (corepkgs, `call-flake.nix`, `get-env.sh`, `tests/lang`) are under the same license.
- `proto/nix_remote.proto` is MIT, from Mic92/nix-grpc-store.

## 7. When to pick it / when not

**Pick it when:**
- You want much faster evaluation of NixOS or nixpkgs drvPaths in CI, or remote-build dispatch from a store-less machine. It ships as a static binary and can push to a daemon, `ssh-ng://` (e.g. nixbuild.net) or `grpc://`.
- You want to replace nix-eval-jobs, nix-fast-build, nix-diff, nvd or nix-direnv with one tool.

It has the strongest measured compatibility evidence in this group: a zero-divergence whole-nixpkgs drvPath check in CI, plus a conformance suite with an explicit known-fail list. It also has the largest team and is in nixpkgs.

**Do not pick it when:**
- You need a local store, local builds or a daemon.
- You rely on registry refs or remote flake roots (`github:…#x`), or on `nix flake lock`.
- You need a REPL.
- You need byte-identical error text.
- You are not comfortable running admitted LLM-ware with "gaping holes" possible.
- You embed it in a long-running process (it never frees memory).

## Gaps

- I did not read the nixbot build log for `nixpkgs-eval`, so I cannot say whether build 3027 re-ran it or hit cache, or how many attributes it covered.
- I did not inspect what `nix-pbt` tests.
- I did not check the ramdisk or outpaths results of the PR bench workflow.
- I did not open the `bench/results/*.json` raw samples beyond the `.md` summaries.
- I did not verify that cache.numtide.com serves iets.
