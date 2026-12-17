+++
name = "nix-alt-tvix"
description = "Tvix -- reimpl, last commit 403"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Tvix

class: reimpl | report status: active (eval/nix-compat; store work moved to Snix) | runnable CLI: REPL/CLI (`//tvix/cli`, "preliminary") | in nixpkgs: no

live repo status, read 2026-12-08T04:00:37Z via http get: `{"how": "http get", "http": 403}`

## discovery report entry

- **URLs:** https://code.tvl.fyi/tree/tvix (canonical; Cloudflare challenge blocked curl), GitHub mirror https://github.com/tvlfyi/tvix, https://tvix.dev (unreachable this session), bolt https://bolt.tvix.dev (cited, not fetched)
- **Language / license:** Rust, GPL-3.0.
- **Status:** mirror last commit 2026-11-29. That commit is depot-wide ("chore(3p/sources): bump channels"). The newest tvix-specific commit is 2026-05-24 "feat(tvix/verify-lang-tests): also check against Lix" (GH API, `commits?per_page=100`).
- **Current scope:** the website source lists `//tvix/cli` ("preliminary REPL & CLI"), `//tvix/eval`, `//tvix/nix-compat`, `//tvix/serde`, `//tvix/simstore` (website/landing-en.md via GH API). Store/castore/build work continued in Snix after the 2025 fork.
- **Backer:** TVL; NLnet project page exists (https://nlnet.nl/project/Tvix/, seen in search, not fetched).
- **Forks seen:** https://github.com/layus/tvix (2026-02-24, "WIP, working .drv upload"). https://github.com/thkoch2001/tvlfyi_depot ("clone of https://code.tvl.fyi").
- **Related:** cachix/arewetvixyet.com (empty repo). devenv announced switching to Tvix (https://discourse.nixos.org/t/devenv-is-switching-nix-implementation-to-tvix/54753, title from Discourse search API).

## deep dive (15-tvix.md, subagent report, URL per claim)

# 15. Tvix -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** means a test
or CI result I could read. **SELF-REPORTED** means the project's own prose. **DERIVED** means I counted it from the repo
tree. **ASSUMED** means my inference.

Pinned sources:

- GitHub mirror `tvlfyi/tvix`, default branch `canon`. HEAD is `801cb9ef72`, committed 2026-11-29
  (`gh api repos/tvlfyi/tvix/commits?per_page=3`).
- `code.tvl.fyi/tree/tvix` returned HTTP 403 (Cloudflare). `tvix.dev` returned 000 (no answer). `tvl.fyi/blog/*`,
  `b.tvl.fyi`, `cl.tvl.fyi`, `bolt.tvix.dev` and `nlnet.nl/project/Tvix/` returned 200 (curl, this session).

## 1. What it is, who runs it, why

- "Tvix is a new implementation of the Nix language and package manager" (README,
  `gh api repos/tvlfyi/tvix/contents/README.md`).
- It is run by TVL (The Virus Lounge) in their monorepo `depot` at `//tvix`. Reviews happen on Gerrit
  (https://cl.tvl.fyi) and bugs go to https://b.tvl.fyi (README). The GitHub repo is a read-only josh mirror: "We do not
  accept code contributions or issues outside of the methods outlined above" (README).
- Why, from the announcement "Tvix: We are rewriting Nix" (2021-12-01, tazjin, https://tvl.fyi/blog/rewriting-nix):
  - "Evaluating the Nix programming language ... is currently very slow."
  - Before Tvix they made 250+ commits on a Nix 2.3 fork and "realised that we were treading water: Some of our ideas are
    too architecturally divergent from Nix ... and the memory model of Nix causes significant headaches".
  - Stated goals: "fully compatible with nixpkgs", "More efficient Nix language evaluation", IFD "supported first-class",
    "Well-defined interaction protocols" between evaluator, builder and store, and "A builder implementation using OCI".
  - "Tvix is not intended to replace Nix".
- Funding: NLnet "NGI Assure", period "2021-06 -- 2024-08" (https://nlnet.nl/project/Tvix/). The grant has ended.
- Current self-description: "you cannot yet use it as a Nix replacement" (`docs/src/introduction.md`, mirror).

## 2. Architecture

### What is in the tree today

The workspace members are `cli`, `eval`, `eval/builtin-macros`, `glue`, `nix-compat`, `nix-compat-derive`,
`nix-compat-derive-tests`, `serde` and `simstore` (`gh api repos/tvlfyi/tvix/contents/Cargo.toml`). The website landing
page (`website/landing-en.md`) lists the same set:

- `//tvix/cli`: "preliminary REPL & CLI implementation".
- `//tvix/eval`: "an implementation of the Nix programming language".
- `//tvix/nix-compat`: "a Rust library for compatibility with C++ Nix, features like encodings and hashing schemes and
  formats".
- `//tvix/serde`: "using the Nix language for app configuration".
- `//tvix/simstore`: "a store implementation for Tvix that can calculate store paths without doing I/O (but not much more)".

### Design choices

- **Bytecode VM.** The evaluator compiles to bytecode and runs it on a VM. The CLI has `--dump-bytecode`,
  `--trace-runtime` and `--compile-only` ("This will make Tvix act sort of like a linter") (`cli/src/args.rs`). The
  devenv post describes it as "a bytecode virtual machine crafted according to the Crafting Interpreters book"
  (https://devenv.sh/blog/2024/10/22/devenv-is-switching-its-nix-implementation-to-tvix/).
- **Parser.** It uses rnix-parser: "Tvix makes heavy use of rnix-parser in its bytecode compiler" (`eval/README.md`).
  Because of that, Tvix "ignores" parse-okay and parse-fail tests, "since it doesn't implement its own parser".
- **Simulated store.** `tvix-simstore` "implements a simulated Nix store ... similar to the `dummy://` store implemented by
  C++ Nix (>= 2.4)". IFD "will not work". All reads from the store directory error out
  (`simstore/src/lib.rs` doc comment).
- **Original modular design.** Communication between components "will use gRPC". The store would use content-addressed,
  git-tree-like chunking in place of NARs (`docs/src/architecture.md`). The doc now warns that "some of the statements
  below are outdated and neither reflect reality nor desired design anymore".

### Tvix and Snix: what moved where

1. **2025-01-06:** Snix infrastructure was initialised on git.snix.dev. Commits `a52ea3675c` "feat(*): initialize new Snix
   infrastructure" and `bd91cac1f3` (Snix Forgejo commits API).
2. **2025-03-16:** Snix commit `36e4d017f5` "chore(snix): s/tvix/snix/". The same day Snix published its announcement,
   citing a "tug-of-war between differing priorities" (https://git.snix.dev/snix/snix/raw/branch/canon/web/content/blog/2025-03-16-intro/index.md;
   see [16-snix.md](16-snix.md)).
3. **2025-05:** Tvix (Vincent Ambo / tazjin) removed the store stack from Tvix. All of this is from the mirror commit log
   (`gh api repos/tvlfyi/tvix/commits/<sha>`):
   - `d96dc13a09` (2025-05-06): "remove the 'boot' subproject".
   - `cd02fd6ed0`: "remove the 'tracing' crate".
   - `895d816baa` (2025-05-18): "move to simulated store implementation".
   - `cbf8bf9768`: "remove all the gRPC services".
   - 2025-05-27, `chore(tvix/castore): delete project` (`dfaecb029f`): "This project is no longer relevant to Tvix, as
     we are moving to a simpler store model addressed by store paths. If anyone needs this, go to Snix, where it
     continues to live."
   - Same day: `05e54458fc` build, `0129825508` store, `9a95785e7e` nar-bridge, `78bd4dcc34` nix-daemon.
4. **Result:** Tvix is now evaluator + nix-compat + simstore. castore, store, build, nar-bridge, nix-daemon, boot and
   tracing live on only in Snix.

**Stale docs (DERIVED):** the mirror `README.md` still lists `//tvix/build`, `//tvix/castore`, `//tvix/nar-bridge`,
`//tvix/nix-daemon`, `//tvix/store` and `//tvix/tracing`. None of these exist in the tree
(`gh api repos/tvlfyi/tvix/contents/`). The CLI's doc comment still says "Uses configured tvix-{ca,}store and tvix-build
components" (`cli/src/args.rs`). Trust the website landing page and `Cargo.toml`, not the README.

## 3. Install and use

- No binaries, no flake, no nixpkgs package. No `tvix` attr in nixpkgs: `pkgs/by-name/tv` has none, and
  `gh api search/code q='tvix repo:NixOS/nixpkgs'` hits only `arity` and `php-cs-fixer`. No `tvix-eval` crate on
  crates.io (crates.io API: "does not exist").
- Build from source. These steps are copied from `docs/src/getting-started.md`:

  ```console
  $ git clone https://code.tvl.fyi/depot.git:workspace=views/tvix.git
  $ cd tvix
  $ nix-shell
  $ cargo build
  ```

  Full monorepo route: `git clone https://code.tvl.fyi/depot.git`, `direnv allow`, `mg shell //tvix:shell`, `cd tvix`,
  `cargo build`. The binary is `tvix` (``bin` name = "tvix"`, `cli/Cargo.toml`).
- Use: `tvix -E '<expr>'` or `tvix <file>`. Flags include `--strict`, `--raw`, `-I`/`--extra-nix-path`,
  `--drv-dumpdir`, `--compile-only`, `--no-warnings` and `--display-ast` (`cli/src/args.rs`). With no argument it is a
  REPL (`cli/src/repl.rs` exists).
- Browser: Tvixbolt at https://bolt.tvix.dev (landing page; HTTP 200 this session).
- Caveat: "We only use and test Nix builds of our software against Nix 2.3" (README, Compatibility).

## 4. Compatibility with CppNix

### Language conformance

- **SELF-REPORTED:** "The interpreter aims to be compatible with `nixpkgs`, on the foundation of Nix 2.3" and "The
  evaluator is not yet feature-complete" (`eval/README.md`).
- **DERIVED from the tree** (`gh api repos/tvlfyi/tvix/git/trees/canon?recursive=1`, not truncated, 1288 entries):
  - `eval/src/tests/nix_tests/`: 100 `eval-*.nix` and 25 `parse-*.nix` sit in the passing directory. 24 `.nix` sit in
    `nix_tests/notyetpassing/`.
  - So the vendored CppNix eval cases are **100 passing vs 24 known failures (~81%)**.
  - Notable not-yet-passing cases: `eval-okay-context.nix`, `eval-okay-context-introspection.nix`, `eval-okay-path.nix`,
    `eval-okay-import.nix`, `eval-okay-search-path.nix`, `eval-okay-getattrpos*.nix`, `eval-okay-fromTOML-timestamps.nix`,
    `eval-okay-floor-ceil.nix`, `eval-okay-zipAttrsWith.nix`, `eval-okay-replacestrings.nix`, `eval-fail-undeclared-arg.nix`.
  - Caveat: the vendored set "is sporadically updated by manually syncing" (`eval/README.md`). It is Nix-2.3-era:
    ~125 cases against 467 `tests/functional/lang/*-{okay,fail}-*.nix` in CppNix tag 2.35.4
    (`gh api repos/NixOS/nix/git/trees/2.35.4?recursive=1`).
- Tvix's own suite `tvix_tests` has 310 `.nix` files with 7 in `notyetpassing` (DERIVED, same tree).
- **MEASURED-ish:** the newest Tvix-specific feature commit is `b68488f174` "feat(tvix/verify-lang-tests): also check
  against Lix" (authored 2026-02-24). It describes Lix 2.94's changed value pointer equality as "the biggest difference
  Lix currently exhibits" (`gh api repos/tvlfyi/tvix/commits/b68488f174`). The `verify-lang-tests` targets are not in
  the mirror: `workspace.josh` excludes every `default.nix`. So I could not read the CI results.

### nixpkgs evaluation

- **SELF-REPORTED, 2024:**
  - "We added integration tests in CI that ensure that the paths we calculate match C++ Nix ... we test against the
    Firefox derivation" (https://tvl.fyi/blog/tvix-update-february-24).
  - "evaluating parts of nixpkgs and ensuring we produce the same derivations" (https://tvl.fyi/blog/tvix-update-august-24).
  - Both predate the 2025 move to simstore.
- **Current harness:** `scripts/bench-windtunnel.sh` times `tvix -E '(import <nixpkgs> {}).hello.outPath'` and the
  `pkgsCross.aarch64-multiplatform` variant with hyperfine. It records timing, not correctness (mirror file).
- I found no full-nixpkgs eval result for Tvix.

### Store, daemon and derivations

- **Store / daemon protocol:** none in Tvix now. The nix-daemon and store crates were deleted 2025-05-27 (section 2).
  simstore computes store paths but never writes to or reads from a store.
- **Derivations:** `nix-compat` (shared lineage with Snix) handles ATerm `.drv` parsing and output path calculation. The
  CLI can dump `.drv` files with `--drv-dumpdir` "only for debugging and diffing purposes" (`cli/src/args.rs`).
  `glue/src/tests/` holds known-good `.drv` fixtures (tree listing).

## 5. Features, limitations, issues, maintenance

### Features

- Bytecode VM with AST/bytecode dumping.
- Lint-like `--compile-only`.
- WASM build (Tvixbolt).
- `tvix-serde` for Nix-as-config in Rust apps.

### Limitations and known issues

Open bugs on https://b.tvl.fyi (fetched this session):

- #366 "tvix: implement `__structuredAttrs`"
- #376 "tvix: reference scanning for store paths"
- #397 "Stack overflow when builtins.toXML is given a derivation"
- #414 "`builtins.readFile` does not accumulate the context strings"
- #363 "Excessive strictness involving `//` and fixpoints causing infrec"
- #362 "`inherit` of missing attribute is not caught during `tryEval`"
- #349 "nixpkgs does not honor its own lib/minver.nix and this breaks tvix"
- #460 "tvix-serde 2x-encoding JSON strings?" (opened 2026-05-27)

Most are from 2023-2024.

### Maintenance

- **Mirror activity:** 4 of the last 5 mirror commits are depot-wide channel bumps. The newest is
  `chore(3p/sources): bump channels & overrides`, committed 2026-11-29 (`gh api repos/tvlfyi/tvix/commits`).
- **Tvix-path commits since 2025-12-07** (`commits?path=<dir>&since=2025-12-07`): eval 7, cli 1, glue 2, simstore 2,
  nix-compat 2, serde 0. Several are channel bumps that touch those paths. Real Tvix feature work in that window:
  - `0424cc3bbb` (2025-12-07) simstore fix
  - `0381ff7b28` (2025-12-08) shell.nix fix
  - `d10ec90fb5` (2026-01-24) oracle test fix
  - `b68488f174` (2026-02-24) Lix lang-test check
- **Contributors:** 51 entries in `gh api repos/tvlfyi/tvix/contributors?anon=1` (paginated). Top: flokli 1335,
  tazjin 852, sternenseemann 296, glittershark 146, edef1c 118. flokli is Florian Klink, who now leads Snix (see
  16-snix.md; 643 of 933 Snix commits in the last year).
- `OWNERS`: adisbladis, flokli, aspen, sterni, tazjin (mirror file).
- **GitHub:** 1128 stars, 20 forks, issues disabled (`gh api repos/tvlfyi/tvix`).
- **devenv:** announced "devenv is switching its Nix implementation to Tvix" (2024-10-22, devenv blog). It did not
  land: cachix/devenv's current `Cargo.toml` depends on `nix-bindings-*` from `cachix/nix-bindings-rust` branch `2.35`
  (CppNix C bindings), and `rg -i 'snix|tvix'` finds nothing (`gh api repos/cachix/devenv/contents/Cargo.toml`).
  `cachix/snix` ("Our development fork for https://git.snix.dev/snix/snix") was last pushed 2025-12-02.

## 6. License

GPL-3.0 for all code. The protobuf definitions are MIT ("with the exception of the protocol buffer definitions ...
(MIT)", README). The LICENSE file is GPLv3 (`gh api repos/tvlfyi/tvix/contents/LICENSE`). Few protobufs remain now
that the gRPC services are gone (ASSUMED from section 2).

## 7. When to pick it / when not

Pick it:

- You want to embed a pure Nix evaluator in a Rust program, for config (`tvix-serde`) or analysis. You can accept GPL-3.0
  and git dependencies.
- You want a small evaluator-only tree that TVL maintains for their own needs, with an "on the foundation of Nix 2.3"
  stance.

Do not pick it:

- For anything that builds, substitutes or talks to a store or daemon. Those parts were deleted in May 2025 and moved to
  Snix.
- As a `nix` replacement. The project says so itself.
- If you need recent language semantics. It targets Nix 2.3, about 19% of its vendored (old) CppNix eval tests are
  known failures, and feature work has been near zero since 2025-12.
- If you want the actively developed Rust Nix. That is Snix (#16), which carries the same evaluator lineage plus the store
  and builder.

## Gaps

- **Canonical sources:** code.tvl.fyi (403 Cloudflare) and tvix.dev (no answer) were unreachable. docs.tvix.dev returned
  301 and I did not follow it.
- **CI results:** the `verify-lang-tests` and nixpkgs-eval CI targets live in `default.nix` files that `workspace.josh`
  excludes from the mirror. Buildkite (https://buildkite.com/tvl/tvix) returned 200, but the page is a JS app and I could
  not read results. The pass/fail figures above are from the `notyetpassing` directory layout, not from a CI run.
- **Full-nixpkgs eval:** no compatibility number found for current Tvix.
- **NLnet:** I did not see whether a follow-up grant exists beyond the 2021-06 to 2024-08 NGI Assure grant.
- **Issue counts:** the b.tvl.fyi open-issue total was not counted exactly. The listing page mixes Tvix and other depot
  issues.
