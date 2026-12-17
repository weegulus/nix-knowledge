+++
name = "nix-alt-hnix"
description = "hnix -- lang-only (+ store via hnix-store), last commit 2026-03-17: \"Parser, evaluator and type checker for the Nix language written in Haskell\". `derivationStrict` relies on hnix-store-remote and a real Nix (README)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-store-via-hnix-store"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# hnix

class: lang-only (+ store via hnix-store) | report status: active (slow) | runnable CLI: yes (`hnix`) | in nixpkgs: yes, `haskellPackages.hnix` 0.17.0 (not broken)

live repo status, read 2026-12-08T04:00:46Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-03-17T06:37:57Z", "last_commit": "2026-03-17T06:36:57Z", "default_branch": "master", "stars": 846, "fork_of": null, "license": "BSD-3-Clause"}`

## discovery report entry

- **URLs:** https://github.com/haskell-nix/hnix, https://hackage.haskell.org/package/hnix
- **Language / license:** Haskell, BSD-3-Clause.
- **Status:** active, slow. Last commit 2026-03-17 (GH API).
- **What:** "Parser, evaluator and type checker for the Nix language written in Haskell". `derivationStrict` relies on hnix-store-remote and a real Nix (README).
- **nixpkgs:** `haskellPackages.hnix` 0.17.0, `broken=false`, `mainProgram=hnix`.

## deep dive (26-hnix.md, subagent report, URL per claim)

# 26. hnix (+ hnix-store) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned:

- hnix `master` HEAD `b2ac3b41` (2026-03-17), `gh api repos/haskell-nix/hnix/commits`.
- hnix-store `master` HEAD `bf2be1ff` (2026-11-24), `gh api repos/haskell-nix/hnix-store/commits`.

## 1. What it is, who runs it, why

- "Parser, evaluator and type checker for the Nix language written in Haskell."
  (https://github.com/haskell-nix/hnix/blob/master/ReadMe.md)
- Goal: "Currently, the main high-level goal is to be able to evaluate all of Nixpkgs" (ReadMe, "Evaluating Nixpkgs").
- Age: the oldest project in this group. Repo created 2014-06-28 (`gh api repos/haskell-nix/hnix`). 846 stars, 119 forks.
- Who:
  - `hnix.cabal` lists author and maintainer as John Wiegley (`(email omitted)`). `CODEOWNERS` is `/ @jwiegley`.
  - Top contributors (`gh api repos/haskell-nix/hnix/contributors`): Anton-Latukha 1823, jwiegley 1075, kmicklas 64,
    mightybyte 60, layus 51, ...
  - Recent commits (2025-11 to 2026-03) are all jwiegley's.
- The repo has a `CLAUDE.md` (added 2025-11-15). 8 of the 10 commits on 2026-03-17 carry "Co-Authored-By: Claude Opus
  4.6" (`gh api repos/haskell-nix/hnix/commits`). Those commits are formatting, CI and infra, not evaluator work
  (commit subjects: "Format all Haskell code with fourmolu", "Add comprehensive CI quality checks workflow", ...).

## 2. Architecture

- **Reimplements:** the parser, a lazy evaluator, a pretty-printer, a type inferencer (`src/Nix/Type/Infer.hs`), a
  linter (`Nix/Lint.hs`), a REPL (`main/Repl.hs`) and an expression reducer (`Nix/Reduce.hs`). File list is from `gh
  api repos/haskell-nix/hnix/git/trees/master?recursive=1`.
- **Does not reimplement:** the store, the daemon or the builder. "current `derivationStrict` primOp implementation and so
  evaluations of a derivation into a store path currently rely on the `hnix-store-remote`, which for those operations
  relies on the running `nix-daemon`, and so operations use/produce effects into the `/nix/store`. Be cautious - it is
  effectful" (ReadMe "Prerequisites").
- **Still shells out to Nix:** "Tooling is WIP, `nix-shell` and `nix-store` are still used for their purpose, so, to
  access them Nix is required to be installed" (ReadMe).
- **Design:** recursion schemes and "abstract definitional interpreters".
  - `type NExpr = Fix NExprF`, and values are `type NValue t f m = Free (NValue' t f m) t`. Behaviour like tracing,
    error context or memoisation is injected with `adi` (`CLAUDE.md`,
    https://github.com/haskell-nix/hnix/blob/master/CLAUDE.md).
  - Background reading linked there: https://newartisans.com/2018/04/win-for-recursion-schemes/.
  - The evaluator is polymorphic over effect classes (`MonadEval`, `MonadStore`, ...). That is why hnix gets used as a
    *library* ("HNix already used as a library by several good projects",
    https://raw.githubusercontent.com/wiki/haskell-nix/hnix/Project-status.md).

### hnix-store (the store half)

- "A Haskell interface to the Nix store" (https://github.com/haskell-nix/hnix-store/blob/master/README.md).
- Split into packages:
  - `hnix-store-core` (types and pure operations);
  - `-aterm` (derivation ATerm);
  - `-nar` (NAR pack/unpack);
  - `-db` ("Implementation of the `Nix` store SQLite database");
  - `-json` (Aeson instances);
  - `-readonly` ("Path computation without interaction with the actual `Nix` store");
  - `-remote` ("Nix worker protocol implementation ... via `nix-daemon`");
  - `-tests`.
- `hnix-store-remote` 0.8.0.0 (2026-10-21) brought:
  - "Protocol version updated to 1.38";
  - feature negotiation in the handshake;
  - "Support for the `builder-rpc-v0` interface";
  - initial server-side support since 0.7.0.0 ("proxy daemon acting as MITM proxy").
  - Sources: `hnix-store-remote/CHANGELOG.md` on master, and `ProtoVersion.hs`, where `def` is major 1, minor 38.
- hnix-store is more active than hnix: last commit 2026-11-24 by John Ericson, "Order store paths as Nix does". 14 open
  issues and 4 open PRs (GitHub search API). Top contributors: sorki 511, Anton-Latukha 149, Ericson2314 89, shlevy 62.
- License: Apache-2.0 (`gh api repos/haskell-nix/hnix-store`). A git submodule `upstream-nix` points at NixOS/nix
  (`.gitmodules`).

## 3. Install / use

- **nixpkgs:** `haskellPackages.hnix`. Hydra job `nixpkgs/unstable/haskellPackages.hnix.x86_64-linux` latest build
  355486615 is `hnix-0.17.0`, `buildstatus 0` (success), timestamp 2026-11-24 (Hydra JSON API,
  https://hydra.nixos.org/job/nixpkgs/unstable/haskellPackages.hnix.x86_64-linux/latest).
  - nixpkgs builds it with `hnix = doJailbreak super.hnix;` in `configuration-common.nix`.
  - It pins `hnix-store-core < 0.7` / `hnix-store-remote < 0.7` because "hnix 0.17.0 doesn't support hnix-store-core >=
    0.8" (`configuration-hackage2nix/main.yaml` on nixpkgs master).
- **Hackage:** latest `hnix` is 0.17.0, uploaded 2023-11-20T21:56:55Z
  (https://hackage.haskell.org/package/hnix/upload-time; version list from `/package/hnix/preferred`).
- **From source** (ReadMe): `git clone https://github.com/haskell-nix/hnix.git && cd hnix`, then `cabal v2-configure &&
  cabal v2-build`. Optional binary cache: `cachix use hnix`. Or `nix-build` with `--arg` options from `default.nix`.
- **Flake:** `flake.nix` uses haskell.nix with `compiler-nix-name = "ghc910"`, `packages.default =
  flake.packages."hnix:exe:hnix"`, and sets `packages.hnix.doCheck = false`.

Usage (ReadMe):

```shell
hnix file.nix                                   # parse + pretty-print
hnix --eval file.nix
hnix --eval --expr 'import <nixpkgs> {}'
hnix --eval --strict --expr '{ x = true; }'
hnix --eval --expr "import <nixpkgs> {}" --find
hnix -v2 --values --thunk --eval --expr 'import <nixpkgs> {}'   # provenance, hnix-only
hnix --reduce bug.nix --eval --expr 'import <nixpkgs> {}'       # test-case reducer, hnix-only
hnix --repl
```

## 4. Compatibility with CppNix

- **Language test corpus is old.** hnix vendors CppNix `tests/lang` from NixOS/nix commit `6c2af1f2`
  (`data/nix/README.md`). That commit is dated 2021-11-08 (`gh api repos/NixOS/nix/commits/6c2af1f2...`). The vendoring
  happened 2023-11-21 ("nuke submodule" / "Populate data/nix/tests/lang"). So hnix is tested against **Nix 2.4/2.5-era
  language semantics**, and everything since then (pipe operators, newer builtins, changed error formats) is untested.
- **Known failing upstream tests** (`tests/NixLanguageTests.hs`, `newFailingTests`, "tests, which have never yet
  passed"):
  - `eval-okay-fromTOML`, `eval-okay-zipAttrsWith`, `eval-okay-tojson`, `eval-okay-search-path`, `eval-okay-sort`;
  - `eval-okay-path-antiquotation`, `eval-okay-getattrpos-functionargs`, `eval-okay-attrs6`.
  - Two more are deliberately skipped as "misfeature" quirks: `eval-okay-strings-as-attrs-names`, `eval-okay-hash`.
  - **MEASURED as a list in source. The pass/fail run itself was not observed.**
- **Missing builtins** (meta issue #1030 "Meta: add builtins", open):
  - #1055 `zipAttrsWith`, #1034 `fetchGit`, #233 `filterSource`, #240 `storePath`, #273 `builtins.builtins`, #162
    `fetchTarball` through Haskell. All open (`gh api repos/haskell-nix/hnix/issues/<n>`).
  - Plus "Of smaller importance": `fetchMercurial`, `fromTOML`.
- **nixpkgs:** the test suite's "Nixpkgs" check, `ensureNixpkgsCanParse`, only **parses** every file in a pinned
  nixpkgs tarball. It doesn't evaluate them (`tests/Main.hs`), and runs only with `NIXPKGS_TESTS`/`ALL_TESTS`.
  - The wiki says "HNix produces output paths on par with Nix. HNix for example manages to properly evaluate
    `nixpkgs.firefox`." **SELF-REPORTED, and stale:** that wiki page was last edited 2021-01-13
    (https://github.com/haskell-nix/hnix/wiki/Project-status/_history).
  - `CLAUDE.md` (2025) lists "Full Nixpkgs evaluation" as still "In Progress".
- **Tests are off in packaged builds:** "Tests disabled by default (`doCheck = false`) due to store interaction"
  (`CLAUDE.md`). The flake confirms `doCheck = false`.
- **Store / derivations:** `derivationStrict` goes through `hnix-store-remote` to a real daemon (ReadMe). Derivation
  serialisation lives in `src/Nix/Effects/Derivation.hs`. No independent measurement of `.drv` parity was found.

## 5. Features, limitations, known issues, maintenance

- hnix-only features (ReadMe): `--values --thunk` provenance, `--trace`, `--reduce` (minimises a failing expression), a
  type checker, a REPL, and use as a Haskell library.
- **CI is red.** The nightly "Hackage, Cabal, Linux" scheduled workflow has failed every day from 2026-11-25 through
  2026-12-07 (`gh api repos/haskell-nix/hnix/actions/runs`). Its last success was 2026-10-21T07:58Z.
  - Failing step: "Build". The log of job `146618383444` shows: "Failed to build hnix-store-json-0.2.0.0 (which is
    required by test:hnix-tests from hnix-0.17.0 ...)" with "Module ‘System.Nix.Build’ does not export
    ‘BuildSuccess(..)’" and similar errors.
  - This lines up with the hnix-store 0.8 release on 2026-10-21. hnix's bounds (`hnix-store-core >= 0.6.0 && < 0.9`,
    `hnix.cabal`) let cabal pick an incompatible mix (ASSUMED cause).
  - The fix is open, not merged: PR #1119 "porting to recent hnix-store-core and hnix-store-remote" (2026-11-09, by
    GuillaumedeVolpiano) and the older PR #1112 "Adapt to new `hnix-store`" (2024-11-01, sorki).
- Dev shell broken report: issue #1118 (2026-05-17), "nix-shell doesn't evaluate". It hits infinite recursion in
  `default.nix`'s overlay.
- Maintenance numbers (GitHub search API, 2026-12-07):
  - 133 open issues, 15 open PRs; 367 closed issues, 576 closed PRs.
  - 19 commits on `master` since 2024-02-01, all of them build, format or CI work.
  - No Hackage release since 0.17.0 (2023-11-20).
  - **Verdict: maintenance mode.** The infra gets touched, and the evaluator hasn't moved in about two years (ASSUMED
    from commit subjects).

## 6. License

BSD-3-Clause (`hnix.cabal` `license: BSD-3-Clause`, `gh api repos/haskell-nix/hnix`). The repo holds two copies:
`License` ("Copyright (c) 2014") and `LICENSE.md` ("2014-2025"). The vendored Nix tests are GPLv2-labelled in
`data/nix/README.md` ("Extracted from https://github.com/NixOS/nix (GPLv2)"). hnix-store is Apache-2.0.

## When to pick it / when not

- **Pick it** if you want to work on the Nix language *from Haskell*: a parser/AST library, a linter, a pretty-printer,
  or type-inference experiments. The same goes for hnix-store, if you need a Haskell worker-protocol client or NAR/ATerm
  code (that one is maintained).
- **Don't pick it** as a `nix-instantiate` replacement.
  - Its language baseline is Nix 2.4-era (2021), with known missing builtins (`fetchGit`, `filterSource`, `storePath`,
    `zipAttrsWith`, `fromTOML`).
  - Full nixpkgs evaluation is self-described as "in progress".
  - There has been no release since 2023, and master CI is red.
  - Derivation evaluation has side effects on `/nix/store` through the daemon.

## Gaps

- I didn't run the language test suite, so the real pass count today is unknown. Only the source-declared failing list
  was read.
- I couldn't verify whether `hnix --eval` on current nixpkgs `hello` or `firefox` works today. No recent artifact was
  found, and the wiki claim dates to 2021.
- Which hnix-store-remote protocol version nixpkgs' `haskellPackages.hnix` actually links: nixpkgs pins it below 0.7, so
  0.6.x. I didn't check that version's protocol constant.
- `packdeps` reverse-dependency list: not fetched.
