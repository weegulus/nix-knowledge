+++
name = "nix-alt-elnix"
description = "elnix -- lang-only (transpiler), last commit 2026-10-24"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-transpiler"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# elnix

class: lang-only (transpiler) | report status: active | runnable CLI: yes (`bin/elnix`) | in nixpkgs: no

live repo status, read 2026-12-08T04:01:10Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-10-24T16:20:21Z", "last_commit": "2026-10-24T10:41:16Z", "default_branch": "main", "stars": 0, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/clhodapp/elnix. Emacs Lisp, MIT. Last commit 2026-10-24 "docs: record nixpkgs parity with nix-eval-jobs" (GH API).
- "compiles Nix to Emacs Lisp… computing the same derivations Nix computes". Counterpart of fzakaria/jinx (README).

## deep dive (58-elnix.md, subagent report, URL per claim)

# 58. elnix -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `c5066441` (2026-10-24), `gh api repos/clhodapp/elnix/commits`.

## 1. What it is, who runs it, why

- Repo description: "Nix compiled to Emacs Lisp, with the derivations Nix computes" (`gh api repos/clhodapp/elnix`).
- README: "elnix compiles Nix to Emacs Lisp and evaluates it, computing the same derivations Nix computes. It is the
  Emacs Lisp counterpart of jinx, which does the same for TypeScript, and follows the design jinx describes where the
  two languages allow it." (https://github.com/clhodapp/elnix/blob/main/README.md).
- Who: Chris Hodapp (`clhodapp`, `gh api users/clhodapp`). The contributors API lists only `clhodapp 12`. He also
  wrote #59 nixpkgs-rust.
- AI authorship is **CONFIRMED**. All 12 commits carry `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
  (`gh api repos/clhodapp/elnix/commits`, rg count 12/12).
- Why, in their words (https://github.com/clhodapp/elnix/blob/main/docs/development/product.md, "Why it is in this
  workspace"): "An evaluator that runs in the same Lisp image as the editor can answer questions about the Nix code being
  edited ... without starting a Nix process, and it is a second, independent implementation of the derivation hashing
  the trust work depends on." It refers to the author's private workspace ("the operating model in
  `docs/development/agent-integration.md` of the workspace"), which is not public.
- Built in one day. All 12 commits are dated 2026-10-24, 04:18Z to 10:41Z. The first is `b46bf259` "feat: compile Nix to
  Emacs Lisp and evaluate it". It was renamed from "nixel" in `bfc7168d`.

## 2. Architecture

A **compiler (Nix -> Emacs Lisp) and runtime**, run inside `emacs --batch`. Evaluation only: "elnix never writes to the
store and does not build" (README). No daemon client. Source: https://github.com/clhodapp/elnix/blob/main/docs/development/tech-stack.md.

- Pipeline:
  1. `elnix-parse.el` parses into plain lists.
  2. `elnix-compile.el` emits one Lisp form per file.
  3. `elnix.el` byte-compiles and caches it under `ELNIX_CACHE_DIR`, keyed by the SHA-256 of the compiler and the source.
  4. `elnix-runtime.el` and `elnix-builtins.el` run it.
- Value mapping:
  - A thunk is a cons cell ("`consp` is a bytecode opcode").
  - `false` is `nil`, lists are vectors, and attrsets are `eq` hash tables keyed by interned symbols.
  - Strings are unibyte so that byte semantics match Nix.
- "The `derivation` builtin is Nix code (`corepkgs/derivation.nix`), as it is in Nix." Regexes are parsed to Emacs syntax
  and run with `string-match`.
- No packages outside Emacs itself. Requires Emacs 31 or later (README).
- Flake built on the author's own `nix-caisson/caisson` framework ("The foundation framework for composable Nix flakes",
  `gh api repos/nix-caisson/caisson`).

## 3. Install / use

Not in nixpkgs (`pkgs/by-name/el/elnix/package.nix` on master returns 404). No releases.

Flake: `packages.<system>.default = elnix` for x86_64-linux and aarch64-linux
(`configs/flake/elnix/default.nix`, `flake.nix`). The package wraps `emacs-nox`. At the pinned nixpkgs `09063bd1`,
`emacs-nox = emacs31-nox`, version 31.1 (read from
`pkgs/top-level/all-packages.nix` and `pkgs/applications/editors/emacs/sources.nix` at that rev), so the Emacs 31
requirement is met. The flake comment says:

```zsh
nix run github:clhodapp/elnix -- eval -E '1 + 1'
```

From the README and https://github.com/clhodapp/elnix/blob/main/docs/development/commands.md:

```zsh
emacs --batch -Q -L lisp -f batch-byte-compile lisp/*.el
bin/elnix eval -E '(import <nixpkgs> { }).hello.drvPath'
bin/elnix eval --json -A hello.name /path/to/nixpkgs
bin/elnix drv-path -A hello /path/to/nixpkgs
bin/elnix compile file.nix
bin/elnix drv-paths --shard 0/24 pkgs.nix
```

From Emacs Lisp: `(require 'elnix)`, then `elnix-eval-string`, `elnix-eval-file`, `elnix-import-path` (README).

## 4. Compatibility with CppNix

| claim | status | evidence |
|---|---|---|
| nixpkgs `5adc5083`, x86_64-linux: 113,175 attributes, all 98,630 drvPaths identical, 14,545 both-error, 0 differ, 0 one-sided | **SELF-REPORTED** | Prose only, in `docs/development/testing.md` "Result on nixpkgs 5adc5083 (2026-10-24)". **No result file, no attribute list, no script output committed** (tree listing). Run with 256 shards on an unnamed machine. Only one system, against jinx's three. |
| nix-conformance (lang) | **Adapter exists, no result published** | `test/conformance-adapter` implements `eval`, `eval-xml` and `check`, and exits 3 (skip) for `parse`, `drv` and `nar`. No pass/fail tally is in the repo or docs. Commit `ba630f9c` is "fix: parser and builtin corners found by nix-conformance". |
| A trivial drvPath matches Nix | **Check defined, CI not run** | The `drv-path` flake check compares `elnix drv-path -E 'derivation { name = "x"; system = "s"; builder = "b"; }'` with Nix's own value (`configs/flake/elnix/default.nix`). One expression. |
| Unit tests | **Minimal** | One ERT file, `test/elnix-toml-test.el` (fromTOML), run in the package's `checkPhase`. |
| CI | **None** | No `.github/` directory. `gh api repos/clhodapp/elnix/actions/runs` gives `total_count` 0. |

Known deviations (tech-stack.md):

- A closed lambda is a byte-compiled constant, so `[ (x: x) ] == [ (x: x) ]` is true. In Nix it is false.
- `«repeated»` printing differs for small lists.
- `parseFlakeRef`, `flakeRefToString` and BLAKE3 are not implemented.
- `sort` is a stable merge sort, not Nix's peeksort. This differs only for throwing or inconsistent comparators.
- Memory: "about four times the memory of Nix" (2.1 GB against a 436 MB heap for `haskell.package-list`, testing.md;
  SELF-REPORTED).

Out of scope (README, product.md): fetching builtins, `scopedImport`, flakes, IFD, content-addressed and impure
derivations.

## 5. Features, limitations, maintenance

- Features: evaluates nixpkgs inside an Emacs image. `drv-paths` emits nix-eval-jobs-shaped output with
  `--shard`/`--split`/`--sub`. `compile-tree` precompiles a tree. A byte-code cache.
- No performance numbers against Nix beyond the memory note. Speed: not found.
- Maintenance:
  - 12 commits, all on 2026-10-24, and **nothing since** (about 6 weeks).
  - 0 stars, 0 forks, 0 issues/PRs (`gh api repos/clhodapp/elnix`, `/issues?state=all`).
  - Unlike nixpkgs-rust it has no pin-bump bot.
- Announcement: none found. Discourse search `elnix` returned no topic. HN Algolia `elnix` since 2026-06 returned only
  Elixir stories.

## 6. License

MIT (`gh api repos/clhodapp/elnix` -> `MIT`). README: "The design follows jinx (MIT, Farid Zakaria); the code is written
for Emacs Lisp from the semantics of Nix."

## When to pick it / when not

- **Pick it** only if you live in Emacs and want to evaluate Nix (attribute values, drvPaths) inside the editor process,
  or as a curiosity and a second jinx-style implementation.
- **Don't pick it** for anything load-bearing:
  - The nixpkgs parity claim has no artifact.
  - There is no CI and no published conformance tally.
  - One ERT file.
  - About 4x Nix's memory.
  - Evaluation only.
  - Written by Claude Opus in one day, and untouched since.

## Gaps

- I did not run anything. The 98,630-drvPath parity number is unverifiable from the repo. Not found: result files, the
  machine, the elnix commit used.
- The nix-conformance pass count was not found anywhere (README, docs, tree).
- Whether `nix run github:clhodapp/elnix` builds today (the caisson framework pinned in `flake.lock`) is ASSUMED, not
  tested.
- The workspace docs it references (`agent-integration.md`) live in a private repo (`clhodapp/ch-nix-workspace`, named in
  nixpkgs-rust's workflow). Not accessible.
