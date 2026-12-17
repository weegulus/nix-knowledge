+++
name = "nix-alt-mlir-nix-mlnix"
description = "mlir-nix (mlnix) -- reimpl, last commit 2026-12-07: \"Nix 2.35.4-compatible evaluator, store and CLI (mlnix) built on an MLIR dialect\". It is meant to be a drop-in for nix-instantiate, nix-build, nix-sto"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# mlir-nix (mlnix)

class: reimpl | report status: active | runnable CLI: yes (`mlnix`, multi-call) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:40Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T13:36:05Z", "last_commit": "2026-12-07T13:36:03Z", "default_branch": "master", "stars": 8, "fork_of": null, "license": "LGPL-2.1"}`

## discovery report entry

- **URL:** https://github.com/jnorthrup/mlir-nix
- **Language / license:** MLIR/C++, LGPL-2.1.
- **Status:** active. Last commit 2026-12-07 (GH API).
- **What:** "Nix 2.35.4-compatible evaluator, store and CLI (mlnix) built on an MLIR dialect". It is meant to be a drop-in for nix-instantiate, nix-build, nix-store and nix. Output is compared with Nix 2.35.4 and Lix 2.91.3. README discloses "ai: yes".

## deep dive (19-mlir-nix.md, subagent report, URL per claim)

# 19. mlir-nix (mlnix) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **SELF-REPORTED** means
the project's own prose or records. **DERIVED** means I counted it from the repo. **ASSUMED** means my inference.
**Nothing here is MEASURED by a third party or by hosted CI: the repo has no `.github/` and no CI** (tree,
`gh api repos/jnorthrup/mlir-nix/git/trees/master?recursive=1`, 2824 entries).

Pinned: `jnorthrup/mlir-nix`, branch `master`.

- HEAD `59621de70`, 2026-12-07T13:36Z, "D3M: record core and full-corpus KIF oracle outcomes"
  (`gh api repos/jnorthrup/mlir-nix/commits?per_page=8`).
- Package version `0.4.0` (`default.nix`).

## 1. What it is, who runs it, why

- GitHub description: "Nix 2.35.4-compatible evaluator, store and CLI (mlnix) built on an MLIR dialect"
  (`gh api repos/jnorthrup/mlir-nix`).
- README, first line: "ai: yes, disclosing". Then: "A Nix evaluator on MLIR, and the dialects and tools grown around it.
  `mlnix` reads Nix, lowers it to the `nix` dialect and evaluates that IR on demand. It is meant to be a drop-in for
  `nix-instantiate`; called as `nix-build`, `nix-store` or `nix`, it behaves as those. It is held to that: its output is
  compared with Nix 2.35.4 and Lix 2.91.3, and a faster answer that differs is not a result."
- **Who:** jnorthrup (Jim Northrup), a personal project.
  - Contributors (`contributors?anon=1`): jnorthrup 607 + 280 anonymous-attributed, "jim" 8+1, `claude` 3, "Claude
    (swstore lane)" 1, tomberek 2, ciq 1.
  - Last 100 commits: jnorthrup 93, jim 4, Claude 3.
  - 6 of the last 100 commit messages match `co-authored-by|claude|codex|generated` (rg count).
- **Why:** the repo is a research vehicle for the author's "TrikeShed" algebra. "Everything here is to build to
  TrikeShed's `PRELOAD.md` as MLIR" (README).
  - `AGENTS.md` (an AI-agent build contract): "All of mlir-nix builds to /Users/jim/work/TrikeShed/PRELOAD.md as MLIR.
    Period."
  - The repo also carries non-Nix tools: KIF/SUMO ontology reasoning (`mlnix-kif`), a Graal/Truffle arm (`graal/`),
    `mlnixci` (a LuCI-style NixOS config UI), and btrfs-compressor research (README "What is here", "Documents").
- Created 2026-10-26. 8 stars, 1 fork (`gh api repos/jnorthrup/mlir-nix`).

## 2. Architecture

From the README "The dialects" and "How the evaluator works".

**Language mix:** MLIR 3.7 MB, C++ 1.4 MB, LLVM IR 0.64 MB, Nix 0.5 MB, Python 0.39 MB, Kotlin 0.2 MB
(`gh api .../languages`).

**Pipeline:** parse, then lower to an MLIR `nix` dialect (29 ops). 121 primops are declared as ops of 24 IRDL dialects
(`include/NixDialect/NixPrims.irdl.mlir`). The primop set is data: `MLNIX_PRIMS_IRDL=file` swaps it.

**Evaluation:**

- "The default evaluator is C++ over nodes". Each SSA value gets a record, and "a thunk holds its node, so evaluating is
  one indirect call".
- A "sea of nodes" schedule, with lazy lowering of lambda bodies under `MLNIX_DEFER=1` (the "demand" schedule). They
  report "89-90%" of lowered ops are never evaluated.
- Attribute sets are dense 16-byte rows.
- An opt-in JIT was tried and removed ("slower than the interpreter (11-12%) and used more memory"). It is preserved at
  commit `3b46257`.
- "The front end still builds a syntax tree."

**Store** (`lib/Store/LocalStore.cpp` header):

- Store objects live in `<realRoot><storeDir>/<hash>-<name>`.
- Metadata lives in `<stateDir>/info/<hash>-<name>`, GC roots in `<stateDir>/gcroots/`.
- `stateDir` defaults to `~/.local/state/mlnix`, or `<realRoot>/nix/var/mlnix`.
- **So it does not use CppNix's SQLite DB** (CONFIRMED from source).
- A "chroot store" mode allows evaluation and fetching where `/nix/store` is not writable, but "building is refused there"
  (`docs/NIX-CLI.md`).

**CLI** (`docs/NIX-CLI.md`):

- mlnix invoked as `nix` (via symlink) implements build/eval/run/shell, `nix profile`, `nix copy`, `nix nar`,
  `nix registry`, `nix search`, `nix key`, `nix flake metadata|show`, `nix repl`, `nix-collect-garbage`,
  `nix-prefetch-url`, and more.
- Much of it is written in Nix itself, embedded as `<nix/cli.nix>`, `<nix/flake.nix>`, `<nix/installable.nix>` and
  `<nix/substitute.nix>`. The host supplies "only bytes and processes: `curl`, `git`, `tar`, `xz`/`zstd`/`bzip2`".

**Flakes** (NIX-CLI.md):

- `builtins.getFlake`/`fetchTree` exist, written in Nix.
- "Not done: writing a lock file, `rev` and dates for an unpinned github ref ..., the flake registry beyond five
  built-in names, `nix flake` sub-commands but `metadata` and `show` of a local flake without inputs."

**Binary caches:**

- Substitution from cache.nixos.org with ed25519 narinfo checks, in the `nix` command only.
- "`mlnix build` and `nix-build` do not substitute".

**Daemon:** none. `docs/GAPS.md` lists `nix daemon` among commands "Left from the list" (pass notes around line 2377).

**Relationship to other projects:** the `graal/` arm is "nix-truffle" (the discovery report lists a separate nix-truffle
entry). Not otherwise related to Tvix or Snix.

## 3. Install and use

- No binaries, no nixpkgs package, no releases. The GitHub releases list was not checked. ASSUMED none, given there is
  no CI or packaging.
- **Flake.** `flake.nix` exposes `packages.<system>.default = import ./default.nix { inherit pkgs; }`, a `kif` check
  and a devShell, on `nixpkgs-unstable`. `default.nix` builds with `llvmPackages_23`: "Not 22: MLIR 22's IRDL loader has
  no case for an `irdl.base` inside an `irdl.any_of`". So the flake ref is `github:jnorthrup/mlir-nix`, a source build
  of LLVM/MLIR consumers. These comment lines are copied from `default.nix`:

  ```
  #   nix-build                       (needs <nixpkgs> on NIX_PATH, or pass pkgs)
  #   nix build                       (flake.nix: the same derivation)
  #   result/bin/mlnix eval -E '1 + 1'
  ```

- **CMake build** (README):

  ```
  cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_C_COMPILER=clang-22 -DCMAKE_CXX_COMPILER=clang++-22 \
        -DLLVM_DIR=/usr/lib/llvm-22/lib/cmake/llvm -DMLIR_DIR=/usr/lib/llvm-22/lib/cmake/mlir
  cmake --build build --target mlnix mlnix-opt mlnix-kif TrikeShedRuntime
  ```

  Note the conflict: the README says LLVM 22 on Linux and 23.1.1 on macOS, while `default.nix` insists on 23.
- **Use** (README):

  ```
  build/bin/mlnix instantiate --eval --strict -E '1 + 2'
  MLNIX_DEFER=1 build/bin/mlnix instantiate --readonly-mode --eval --strict test/nixos-toplevel.nix --arg nixpkgs ./.cache/nixpkgs
  ```

  As `nix`: `ln -s mlnix ~/.local/bin/nix` (NIX-CLI.md). Do not shadow a real Nix on a NixOS system. ASSUMED advice.

## 4. Compatibility with CppNix

All SELF-REPORTED: the author's own hosts ("kali", a Mac, OrbStack), with no hosted CI.

### Language tests

- README, "Parity at this commit" (`59a791b8d`, 2026-12-03 generation): "Nix's language tests 488/488 semantic and
  488/488 exact (stderr too) on both schedules".
- DERIVED: `test/lang/` holds 489 `(eval|parse)-(okay|fail)-*.nix` files: 273 eval-fail, 162 eval-okay, 41 parse-fail,
  13 parse-okay.
- CppNix tag 2.35.4 has 467 such files in `tests/functional/lang` (`gh api repos/NixOS/nix/git/trees/2.35.4?recursive=1`).
  So mlnix's set is upstream's plus about 22 more.
- GAPS.md row B1 shows the history: at `eae7ad5`, "exact 231/488 (semantic 488/488)", then closed over later passes.

### Differential tests

"74/74 identical to Nix 2.35.4, 73/74 identical to Lix 2.91.3" (README). Lix is used as a second reference.

### nixpkgs eval

- The benchmark workloads are compared "byte for byte" against Nix and Lix (README):
  - `test/nixos-toplevel.nix`: the drvPath of a small NixOS config on the nixos-25.05 tarball
  - `test/nixpkgs-drvs.nix`: drvPaths of 73 named packages, including firefox-unwrapped, the kernel, pkgsCross, pkgsStatic
    and pkgsMusl
- No full-nixpkgs walk found.

### Performance

From the README benchmark block, generated from `docs/bench/kali`. i7-6820HK under WSL2, 5 interleaved rounds, commit
`59a791b8d`:

| workload | Nix 2.35.4 min | Lix 2.91.3 min | mlnix demand min | demand / Nix | peak RSS demand vs Nix |
|---|--:|--:|--:|--:|--:|
| nixos-toplevel | 3.92 s | 4.71 s | 2.74 s | ×0.70 | 1051 MB vs 629 MB (×1.67) |
| nixpkgs-73 | 3.74 s | 4.64 s | 2.37 s | ×0.63 | 1009 MB vs 610 MB (×1.65) |

- The README admits regressions: one generation went from ×0.57-0.59 to ×0.90-0.97 after a month of merges, and was
  then partly recovered.
- GAPS.md B68 and B69 ("mlnix is faster than Nix") are still **open**.

### Pure-eval default

GAPS.md B104 is **open**: "Nix's `nix config show pure-eval` is true, mlnix's false". mlnix's `nix` command does not
default to pure evaluation for flakes and installables.

### Store, daemon and derivations

- **Store paths and `.drv` output** match upstream on the workloads (the README's claim of identical outputs).
- **Store DB:** its own metadata layout, not upstream's SQLite (section 2). ASSUMED: paths registered by CppNix are not
  seen as valid by mlnix, and the reverse.
- **Daemon protocol:** none implemented (GAPS.md).
- **Building:** a two-step `/bin/sh` derivation chain was checked on a Mac. "Not checked: a stdenv build."
  (NIX-CLI.md).

## 5. Features, limitations, issues, maintenance

### Features

- MLIR dialects for the Nix language.
- Demand-driven lowering, plus an opt-in prelowered warm-start mode. On the README's prelowered table it reports ×0.40-0.48
  of Nix's time; the asnix column there shows "answer not Nix's" or failures, so that column is not mlnix.
- A `nix` CLI surface with profiles, flakes (read-only lock), NAR tools and signature checking.
- Embeds much CLI logic as Nix code.
- `MLNIX_STATS` instrumentation.

### Limitations

- Builds of real stdenv derivations are not verified (NIX-CLI.md).
- Flake lock writing is not done.
- No daemon.
- Pure-eval default differs (B104).
- Benchmarks come from one WSL2 laptop.
- Docs churn: "The documents last changed in October ... were removed by the D3M integration of 17 November as out of
  date" (README).

### Issues

- GitHub issues: 0 open (`open_issues_count: 0`). Tracking happens in `docs/GAPS.md`: 113 B-rows: 93 closed, 1 "closed on Kali",
  7 partly closed, 11 open, 1 blocked (DERIVED by status column tally).
- GAPS.md also records workspace hygiene: B7 "`graal/` holds uncommitted changes since 2026-11-26".

### Maintenance

- Very active: 100 commits fetched all recent, and HEAD was 2026-12-07.
- Single author driving AI agents ("D3M" integration merges of `claude/*` branches; README's "ai: yes"). No CI, no
  releases.

## 6. License

LGPL-2.1 (`COPYING` is "GNU LESSER GENERAL PUBLIC LICENSE Version 2.1"; GitHub `license.spdx_id: LGPL-2.1`).

## 7. When to pick it / when not

Pick it:

- Research on compiling or evaluating Nix via MLIR. The dialects (`nix`, `son`) and IRDL primop declarations are the
  novel part.
- Experimenting with an evaluator that self-reports faster-than-CppNix eval (about 0.63-0.70x time) at about 1.65x
  memory. Reproduce it yourself first: there is no CI, and all numbers come from the author's machines.

Do not pick it:

- As a production `nix` replacement or on NixOS. It has its own store metadata (not shared with CppNix), no daemon, no
  lock writing, a non-pure default for `nix`, unverified stdenv builds, and no CI or releases.
- If you need a stable, reviewable codebase. It is a single-author, AI-agent-driven repo under rapid churn, explicitly
  subordinated to an external project's (TrikeShed) design contract.

## Gaps

- **No independent verification** of the 488/488 lang tests, the 74/74 differential tests or the benchmarks. There is no
  hosted CI to read. All numbers are the README's or GAPS.md's.
- **Not checked:** GitHub releases list and tags.
- **Not read:** `docs/GAP-ANALYSIS.md`, `docs/LIFECYCLE.md` and `docs/bench/` raw records beyond the README's rendered
  block.
- **Not verified:** whether `nix build github:jnorthrup/mlir-nix` builds (no builds allowed). Unknown whether
  `llvmPackages_23` exists in the nixpkgs-unstable rev its `flake.lock` pins.
- **Untested inference:** cross-visibility between mlnix's store metadata and a CppNix-managed `/nix/store` is ASSUMED
  from the LocalStore layout.
