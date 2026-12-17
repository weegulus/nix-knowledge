+++
name = "nix-alt-nix-truffle-yorickvp"
description = "nix-truffle (yorickvP) -- lang-only (instantiates .drv), last commit 2026-11-12: \"interpreter for the Nix expression language on Truffle/GraalVM, with a JIT, and a language server\". It \"instantiates nixpkgs and NixOS systems to the"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-instantiates-drv"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nix-truffle (yorickvP)

class: lang-only (instantiates .drv) | report status: active | runnable CLI: yes (`nix-truffle`) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:47Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-03T20:53:06Z", "last_commit": "2026-11-12T16:55:01Z", "default_branch": "main", "stars": 1, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/yorickvP/nix-truffle
- **Language / license:** Java (GraalVM/Truffle), MIT.
- **Status:** active. Last commit 2026-11-12 (GH API).
- **What:** "interpreter for the Nix expression language on Truffle/GraalVM, with a JIT, and a language server". It "instantiates nixpkgs and NixOS systems to the same .drv files as Nix". Chromium closure matched Lix byte-for-byte (README).

## deep dive (27-nix-truffle.md, subagent report, URL per claim)

# 27. nix-truffle (yorickvP) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `62f4a768` (2026-11-12). Branch `perf2` HEAD is 2026-12-03 ("Docs: code that isn't compiled runs
without Truffle calls; numbers for 36 configurations"). Both from `gh api repos/yorickvP/nix-truffle/commits/<ref>`.

Distinct from #50 `Undefined01/truffle-nix`, which is a separate, inactive GraalVM project.

## 1. What it is, who runs it, why

- "An interpreter for the Nix expression language on Truffle/GraalVM, with a JIT, and a language server that evaluates
  what you're editing. It's a proof of concept, but a thorough one: it instantiates nixpkgs and NixOS systems to the same
  `.drv` files as Nix." (https://github.com/yorickvP/nix-truffle/blob/main/README.md)
- GitHub description: "proof-of-concept nix interpreter on Truffle/GraalVM" (`gh api repos/yorickvP/nix-truffle`).
- Who: Yorick van Pelt (`yorickvP`), the only contributor with 126 commits (`gh api
  repos/yorickvP/nix-truffle/contributors`).
  - It shows up in "Tweag+Nix dev update #60" (2026-11-20): "yorickvP benchmarked parallel evaluation with Nix,
    nix-eval-jobs, as well as the LLM-written iets, fix, and his own nix-truffle"
    (https://discourse.nixos.org/t/81357). Read from the post's first-post JSON. That suggests a Tweag context
    (ASSUMED).
- Why: framed as a proof of concept of Nix on Truffle. The design follows Edward Kmett's `thc` (Haskell on Truffle)
  for laziness (`docs/internals.md`). Speed and a smart LSP are the stated payoffs (README "What's in it").
- **AI disclosure: all 126 commits on `main` carry "Co-Authored-By: Claude ..."** (89 say "Claude Opus 5.5", 37 say
  "Claude"). Many also link a `Claude-Session:` URL (`gh api --paginate repos/yorickvP/nix-truffle/commits`, scanning
  messages).
- History: first commit 2026-09-29 ("Tiny Nix interpreter on Truffle/GraalVM"), last on `main` 2026-11-12.

## 2. Architecture

- **Language:** Java on GraalVM Truffle. 132 `.java` files, about 1.2 MB (tree API sum). Built with Maven (`pom.xml`),
  "GraalVM CE 25 + Maven" (`docs/development.md`).
- **Reimplements:**
  - the evaluator ("The whole Nix language and CppNix 2.35's builtins");
  - fetchers (`fetchTree`, `fetchGit`, `fetchTarball`) and flakes (`getFlake`, lock files, `flake lock`);
  - store-path, NAR and ATerm math (`store/StorePaths.java`, `store/Hash.java`, `store/Nar.java`, `store/Derivation.java`);
  - a `nix eval`-like CLI, a REPL, an LSP;
  - a warm evaluation daemon of its own (not a store daemon).
  - (README; `docs/internals.md` "Derivations and the store", "Layout")
- **Store interaction:** "nothing touches the store while evaluating". `--instantiate` then "writes the closure of every
  `.drv` ... to the real store. It uses a small worker-protocol client (`store/DaemonClient.java`, protocol 1.35,
  content-addressed `AddToStore`, so untrusted users can do it). The daemon computes each path itself, and a mismatch
  with ours is an error." (`docs/internals.md`)
  - So the real daemon cross-checks every path it writes. That is a built-in parity check.
  - `--instantiate --read-only` only computes paths (`docs/cli.md`).
- **Not reimplemented:** a builder, a store daemon, or substitution. Import-from-derivation is "an error, since
  evaluation doesn't build" (`docs/compatibility.md`).
- **The Truffle/GraalVM angle** (`docs/internals.md`, `docs/performance.md`):
  - A thunk is a Truffle `RootCallTarget` plus its environment. Forcing is a specialising node with an inline cache, so
    Graal can inline thunk bodies into the code that forces them. Forced values are written back into binding slots.
  - Code is translated lazily: "a NixOS evaluation makes 490k thunk and lambda bodies, of which 20% ever run and 1.5k
    get compiled".
  - Nix code is compiled in one tier after 10,000 runs, because "With Truffle's two tiers, a NixOS evaluation has 1,400
    compilations that take as much CPU time as the evaluation itself".
  - Startup: the JVM uses a JDK 25 AOT cache (38 MB in the package); `1 + 1` takes 0.12 s with it, 0.34 s without.
  - Native images: `.#native` uses the GraalVM CE serial GC ("suit small evaluations only"). `.#native-oracle` uses
    Oracle GraalVM's G1 and is unfree.
  - **Parallel evaluation** (`eval-cores`, "as in Determinate Nix"): thunks are claimed with CAS, and work is shared at
    list, attrset and derivation fan-out points.
  - **Polyglot:** Pkl imports (`import ./config.pkl`), JavaScript and other Truffle languages, and Determinate Nix's
    `builtins.wasm` on GraalWasm (README, `docs/pkl.md`, `docs/polyglot.md`, `docs/wasm.md`).
  - The regex engine is "a port of libstdc++'s `std::regex`", so it matches the edge cases and errors of CppNix's regex
    engine (`docs/compatibility.md`).

## 3. Install / use

Copied from the README:

```sh
nix run github:yorickvp/nix-truffle -- eval nixpkgs#hello.name
nix profile install github:yorickvp/nix-truffle

nix-truffle eval .#nixosConfigurations.host.config.system.build.toplevel.drvPath  # like nix eval
nix-truffle eval --raw nixpkgs#hello.name
nix-truffle repl '<nixpkgs>'
nix-truffle --instantiate '<nixpkgs>' -A hello    # like nix-instantiate (writes .drv files)
NIX_TRUFFLE_DAEMON=1 nix-truffle eval ...         # warm background daemon
nix-truffle lsp                                   # LSP on stdio
```

- Flake packages: `.#default` (JVM, GraalVM CE), `.#native`, `.#native-oracle`. The last is Linux-only, unfree Oracle
  GraalVM, and the flake allows it for that package only (README; `flake.nix` uses `graalvmPackages.graalvm-ce` /
  `graalvm-oracle` from `nixpkgs-unstable`).
- It reads `nix.conf` and accepts `--option` (README).
- Not in nixpkgs: `pkgs/by-name/ni/nix-truffle/package.nix` returns 404 on nixpkgs master. No releases or tags (`gh api
  .../tags` returned nothing).

## 4. Compatibility with CppNix

| claim | status | evidence |
|---|---|---|
| chromium `.drv` is identical to Lix, "all 4,179 derivations and 579 sources", and `nixosTests.cosmic` (6,567 drvs) matches (README) | **SELF-REPORTED** | The README shows a terminal excerpt with the same `.drv` path from both tools. It's backed by `tests/run.sh` with `SLOW=1`, which is not run in any CI (no `.github/` in the tree). |
| "Currently all 64 checks pass against Lix 2.94 (with `SLOW=1`)" (`docs/development.md`) | **SELF-REPORTED** | `tests/run.sh` diffs `nix-instantiate --eval --strict` and nix-truffle over `tests/cases/*.nix` (58 non-helper case files in the tree). It also instantiates `tests/instantiate.nix`, and diffs `hello`/`chromium`/`cosmic` `.drv` paths when `<nixpkgs>` is available. Note: "errors are compared as 'error'", so error text is not compared. |
| `nix eval` CLI "tested against CppNix's output on 208 command lines" | **SELF-REPORTED** | `tests/eval-cli.sh`, `tests/eval-cli/cases.txt` exist. Run with `NIX=/path/to/cppnix/bin/nix`. |
| Passes nix-pbt's "builtins, fetcher, flake and flake-reference suites against CppNix 2.35" (`docs/development.md`) | **SELF-REPORTED** | nix-pbt is real: https://github.com/yorickvP/nix-pbt (Rust, MIT, created 2026-09-26, pushed 2026-11-28). It does property-based differential testing. No run output is published. |
| `--instantiate` paths agree with the real daemon | **Built-in check, by design** | The daemon recomputes each content-addressed path, and "a mismatch with ours is an error" (`docs/internals.md`). Every successful `--instantiate` is a parity check against whatever daemon you run (ASSUMED that holds for all paths written, as documented). |
| Upstream language suite (CppNix `tests/functional/lang`) | **not run** | No reference to it in the docs or tree. Its own case files are used instead. |

Documented gaps (`docs/compatibility.md`):

- **Not supported:** "content-addressed or impure derivations, import-from-derivation (an error, since evaluation
  doesn't build), fetching Git LFS files, `verified-fetches`".
- **Approximations:** "error messages have a location and a derivation trace but no full Nix-style trace ... there is no
  evaluation cache".
- **Known divergence:** CppNix keeps attrsets in symbol-intern order, while nix-truffle sorts by name. So "Only which
  error comes first differs" when forcing several failing attributes.
- **Fetchers:** "nix-truffle copies every fetched tree to the store right away", unlike CppNix's lazy trees
  (`docs/internals.md`).

## 5. Performance (claims vs data)

`docs/performance.md` "Numbers", run on a Ryzen AI Max+ 395 (16C/32T), nixpkgs 26.11pre `9397dcb`:

| | `1+1` | `hello.drvPath` | minimal NixOS toplevel | 36 NixOS configs (doctor-cluster-config) |
|---|---|---|---|---|
| CppNix 2.35 | 0.01 s | 0.18 s | 1.7 s | 70 s |
| Lix 2.94 | 0.01 s | 0.19 s | 1.8 s | (rejects one of the modules) |
| JVM, one run | 0.12 s | 0.50 s | 1.5 s | 7.3 s |
| `eval-cores 1` | | | 2.4 s | 38 s |
| daemon, warm | 0.06 s | 0.17 s | 0.8 s | 5.7 s |
| native CE | 0.003 s | 0.37 s | 5.9 s | |
| native Oracle G1 | 0.015 s | 0.35 s | 1.8 s | 18 s |

- **SELF-REPORTED.** No raw timing files are committed. `bench/run.sh` exists but no outputs do, and the doc gives no
  run counts or variance.
- Honest framing in their own numbers:
  - A cold one-shot `hello` is **2.8x slower** than CppNix (0.50 s vs 0.18 s).
  - Single-threaded NixOS is **slower** (2.4 s vs 1.7 s).
  - The wins come from parallelism (`eval-cores`) and the warm daemon.
- Memory: peak 13.1 GB for all 36 configs vs 10.8 GB on one thread. "(CppNix: 14 GB)".
- The README's chromium figure ("1.2 s against Lix's 1.4 s") does not appear in `performance.md`'s table. It's a
  separate, uncorroborated claim.

## 6. Features, limitations, maintenance

- Features:
  - an LSP that finds the NixOS/home-manager configuration importing the current file. It completes and type-checks
    options and flags conflicts with other modules (README, `docs/language-server.md`);
  - parallel eval, a warm daemon, Pkl/JS/Wasm interop.
- Limitations: see section 4.
  - Heavy runtime: GraalVM, a JVM, multi-GB heaps for large evals.
  - Oracle GraalVM is needed for the good native build.
- Maintenance:
  - 1 star, 0 forks, 0 issues/PRs ever (`gh api repos/yorickvP/nix-truffle/issues?state=all` returned none).
  - Branches `main`, `perf2` (2026-12-03), `pkl-nixos` (2026-10-02).
  - No CI. `nix flake check` "builds the package, runs a few commands and the language server's tests"
    (`docs/development.md`), run locally only.
  - Active in the last month, on a branch.

## 7. License

MIT (`gh api repos/yorickvP/nix-truffle` -> `MIT`), "except for files taken from CppNix, which keep its license,
LGPL-2.1-or-later". Those are `src/main/resources/nixtruffle/corepkgs/` (`derivation.nix`, `fetchurl.nix`,
`call-flake.nix`, `imported-drv-to-derivation.nix`) and `lsp/builtins.json` (README). The flake's `meta.license` is
`[ mit lgpl21Plus ]`.

## When to pick it / when not

- **Pick it**:
  - when evaluating many NixOS configurations that share a package set, where parallel eval gives the biggest claimed
    win (36 configs: 7.3 s vs 70 s);
  - for its options-aware LSP;
  - for Pkl/polyglot experiments;
  - as a differential-testing peer, since nix-pbt and its daemon-cross-checked `--instantiate` make it a useful second
    opinion.
- **Don't pick it**:
  - for one-shot CLI evals, where JVM startup makes it slower than CppNix;
  - for anything needing IFD, CA or impure derivations;
  - on low-memory machines;
  - when you need a supported tool. The author calls it a "proof of concept", it has no CI and no releases, and it's
    fully LLM co-authored.

## Gaps

- I didn't run any tests or benchmarks, so all parity and speed numbers are self-reported.
- `tests/run.sh`'s "64 checks" figure was not reproduced, and the exact Lix/CppNix versions used per run are only stated
  in prose.
- Whether the `perf2` branch numbers (2026-12-03) differ from `main`'s `performance.md` was not compared.
- The nix-pbt result logs were not found.
