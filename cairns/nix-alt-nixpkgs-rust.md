+++
name = "nix-alt-nixpkgs-rust"
description = "nixpkgs-rust -- lang-only (compiler) + builder client, last commit 2026-12-07"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-compiler-builder-client"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# nixpkgs-rust

class: lang-only (compiler) + builder client | report status: active | runnable CLI: yes (`nixpkgs-rust`) | in nixpkgs: no

live repo status, read 2026-12-08T04:01:11Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-07T18:54:48Z", "last_commit": "2026-12-07T18:52:22Z", "default_branch": "main", "stars": 0, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/clhodapp/nixpkgs-rust. Rust, MIT. Last commit 2026-12-07 (GH API).
- "A compiler turns every .nix file of nixpkgs into Rust functions… one binary… evaluates, builds and installs nixpkgs packages without the Nix evaluator… builds them through the Nix daemon" (README).

## deep dive (59-nixpkgs-rust.md, subagent report, URL per claim)

# 59. nixpkgs-rust -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `41a0fab5` (2026-12-07, a bot pin bump), `gh api repos/clhodapp/nixpkgs-rust/commits`.

## 1. What it is, who runs it, why

- Repo description: "nixpkgs compiled to Rust: a binary that evaluates, builds and installs nixpkgs packages"
  (`gh api repos/clhodapp/nixpkgs-rust`).
- README: "A compiler turns every `.nix` file of nixpkgs into Rust functions; the result builds into one binary,
  `nixpkgs-rust`, that evaluates, builds and installs nixpkgs packages without the Nix evaluator. It produces the same
  derivations Nix produces from the same nixpkgs, and builds them through the Nix daemon."
  (https://github.com/clhodapp/nixpkgs-rust/blob/main/README.md).
- Who: Chris Hodapp (`clhodapp`), also the author of #58 elnix. Contributors: `clhodapp 19`, `github-actions[bot] 8`,
  `clhodapp-converge[bot] 3`.
- AI authorship is **CONFIRMED**. 18 commits carry `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (rg over
  `gh api --paginate .../commits`). That is every substantive code commit, from `1131f595` "feat: Add a Nix-to-Rust
  compiler and the runtime it targets" on.
- Why, in their words:
  - "The idea is from jinx, which compiles nixpkgs to TypeScript" (README).
  - "The workspace vision asks for eval-time profiling of the composition layer ... Compiled Nix runs as native code, so
    the ordinary Rust profiling tools (`perf`, flame graphs) apply to it"
    (https://github.com/clhodapp/nixpkgs-rust/blob/main/docs/development/product.md).
- **Activity is misleading.** All code was written on 2026-10-24, between 04:28Z and 16:53Z (the compiler, runtime,
  builds, then perf commits). Every later commit is one of:
  - a `github-actions[bot]` "maint: update flake pins" (the latest is 2026-12-07, which is why the discovery table calls
    it "active");
  - a `clhodapp-converge[bot]` CI sync;
  - a flake-config refactor.

  The last change under `crates/` is 2026-10-24 (commit list).

## 2. Architecture

A **whole-program compiler from Nix to Rust, a runtime, and a nix-daemon client**. It replaces the evaluator,
store-path math, `.drv` writing and `nix-env`-style profiles. It **delegates building to the real nix-daemon**. Sources:
https://github.com/clhodapp/nixpkgs-rust/blob/main/docs/development/tech-stack.md and the `crates/runtime/src/` listing.

- `crates/compiler` (`nixpkgs-rust-compiler`) parses with `rnix 0.15` and `rowan`, and writes a generated Cargo
  workspace (`crates/compiler/Cargo.toml`).
- `crates/runtime` covers values, thunks, ops, builtins, ATerm/derivation, store paths, `daemon.rs`, `build.rs`,
  `install.rs` (profiles), `langtests.rs` and `cli.rs`. Dependencies are md-5, regex, regex-automata, sha1, sha2 and toml
  only.
- "Every expression that must stay lazy becomes a *unit*: a Rust function `fn(e: &[Value], a: Value) -> R<Value>`."
- "nixpkgs becomes about 214 crates, 428 MB of Rust." Generated crates are `opt-level = 0`; the runtime is
  `opt-level = 3` (tech-stack.md).
- The daemon client speaks worker protocol 1.37. From `daemon.rs`: "Protocol 1.37, the last version before the feature
  exchange", `PROTOCOL_VERSION = (1 << 8) | 37`. Ops used include `ADD_TO_STORE`, `ADD_TEXT_TO_STORE` and `BUILD_PATHS`.
- **The binary is nixpkgs.** "The binary is the nixpkgs of the package set it was built from (`pkgs.path`)". "A compiled
  program evaluates only the files it was compiled from. It cannot parse Nix at run time" (README, product.md).
- `<nix/fetchurl.nix>` is compiled from the Nix source in the package set (`pkgs/build-program.nix`).

## 3. Install / use

Not in nixpkgs (`pkgs/by-name/ni/nixpkgs-rust/package.nix` on master returns 404). No releases. The flake exposes
`packages.<system>.default = nixpkgs-rust` and `nixpkgs-rust-compiler` for x86_64-linux and aarch64-linux. The binary is
`platforms = lib.platforms.linux`. The flake's `nixConfig` adds `https://clhodapp.cachix.org` (plus nix-community and
numtide caches) as extra substituters (`flake.nix`).

Copied from the README:

```sh
nix run github:clhodapp/nixpkgs-rust -- build -A hello
nix run github:clhodapp/nixpkgs-rust -- install -A hello
```

Commands: `instantiate -A ATTR`, `build -A ATTR` (links `./result`), `install -A ATTR...` (profile at
`$XDG_STATE_HOME/nixpkgs-rust/profile`), `remove`, `list`, `eval -A ATTR`. The env vars are `NIXPKGS_RUST_PROFILE`,
`NIXPKGS_RUST_ROOT` and `NIXPKGS_RUST_SYSTEM` (https://github.com/clhodapp/nixpkgs-rust/blob/main/docs/development/commands.md).

Build cost if the cachix cache misses: "The generated nixpkgs program takes about 6.5 minutes to build with 16 jobs and
about 1 GB of memory per job" (testing.md). `build-program.nix` says "Each generated crate takes about 1 to 2 GB to
compile" and caps parallel rustc at `jobs ? 8`. Whether the current output is actually in clhodapp.cachix.org: UNKNOWN
(not checked, since that needs evaluating the flake).

## 4. Compatibility with CppNix

| claim | status | evidence |
|---|---|---|
| Nix language tests (`tests/functional/lang` of the Nix in the package set) pass, except 3 known failures | **Check defined; no public run seen** | The `lang-tests` check in `configs/flake-parts/checks/default.nix` compiles the lang dir and runs it. `LANG_TESTS_KNOWN_FAILURES` = `eval-okay-flake-ref-to-string`, `eval-okay-parse-flake-ref`, `eval-okay-import`. `langtests.rs`: "Each `eval-fail-*` test must fail. Standard error is not compared." Tests needing lints or experimental features are skipped. The skip count is unpublished. |
| drvPath parity | **Check defined; tiny scope; no public run seen** | The `drv-parity` check compares `nixpkgs-rust instantiate` against Nix's `drvPath` for **only `hello`, `jq`, `python3`, `git`**, plus `nixos` `installation-cd-minimal`'s `system` (same file). There is no whole-nixpkgs run, unlike jinx and elnix. |
| Golden unit tests ("string escaping and indentation, float printing, regular expressions, store paths") against values observed from Nix | **SELF-REPORTED** | tech-stack.md. They run in the compiler package's check phase (testing.md). Not inspected individually. |
| CI | **No public CI runs the checks** | The only workflow is `notify-workspace.yml`, which dispatches a `converge` workflow in the **private** repo `clhodapp/ch-nix-workspace`. Actions history: 16 runs, all `notify-workspace` (8 success, 8 skipped) (`gh api repos/clhodapp/nixpkgs-rust/actions/runs`). Whether the private workspace runs `nix flake check` is UNKNOWN. |
| Still correct after the weekly nixpkgs pin bumps | **UNKNOWN** | The bot moves the nixpkgs pin weekly (now `c5553051`, `flake.lock`), which changes which nixpkgs is compiled. No public evidence that it still compiles or passes parity at the new pins. |

Bounds (product.md):

- No runtime Nix parsing, so `--arg` takes literals and `import PATH` only. No `scopedImport`.
- No network fetchers during eval. No flakes (`getFlake`, `parseFlakeRef`, `flakeRefToString`).
- Experimental features are "reported as disabled". No `--lint-*`.

## 5. Features, limitations, maintenance

- Features: native-code evaluation of one fixed nixpkgs. Builds via the daemon (which "builds or substitutes the
  dependencies"). `nix-env`-like profiles with generations registered as GC roots (`install.rs`). A selectable `optLevel`
  for the generated code.
- Limitations: each binary is welded to one nixpkgs revision, so changing nixpkgs means recompiling 428 MB of Rust. No
  overlays or config beyond literal `--arg`. No performance comparison with Nix was found, despite the profiling motive
  and the "perf:" commits.
- Maintenance:
  - Code untouched since 2026-10-24. Weekly bot pin bumps continue (latest 2026-12-07).
  - 0 stars, 0 forks, 0 issues, 1 merged PR (by the author, a flake refactor) (`gh api .../pulls?state=all`).
- Announcement: none found (Discourse search `nixpkgs-rust`, HN Algolia `nixpkgs-rust`: no hits).

## 6. License

MIT (`gh api repos/clhodapp/nixpkgs-rust` -> `MIT`).

## When to pick it / when not

- **Pick it** to experiment with native-code (perf-profilable) evaluation of a pinned nixpkgs, or to study a Nix-to-Rust
  codegen and worker-protocol-1.37 client written in one session.
- **Don't pick it** as a Nix replacement:
  - Parity is checked on 4 packages plus 1 NixOS system, with no public CI result.
  - The binary only knows the nixpkgs it was compiled from.
  - No flakes, overlays or arbitrary `.nix` at runtime.
  - The code was written by Claude Opus in one day and is untouched since. "Last commit today" is just a pin bot.

## Gaps

- I did not run anything. No public run of `lang-tests` or `drv-parity` exists. Whether they pass at HEAD is UNKNOWN.
- Whether `clhodapp.cachix.org` has a prebuilt `nixpkgs-rust` for the current pins: not checked (it needs flake eval,
  which would write to the store).
- No eval-speed numbers against Nix were found in the README, docs or tree.
- The private `clhodapp/ch-nix-workspace` (the converge target) is inaccessible.
