+++
name = "nix-alt-beryl"
description = "Beryl -- frontend, last commit 2026-11-25"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "frontend"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Beryl

class: frontend | report status: active | runnable CLI: yes | in nixpkgs: no

live repo status, read 2026-12-08T04:01:37Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-11-25T04:38:23Z", "last_commit": "2026-11-25T04:32:21Z", "default_branch": "main", "stars": 0, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URL:** https://github.com/strommach/beryl. Rust, MIT. Last commit 2026-11-25 (GH API).
- "A Lua-driven, /nix/store-compatible package manager… 100% binary and store compatibility". It consumes upstream nixpkgs binaries and has LocalStore/DaemonStore modes (README).

---

## deep dive (94-beryl.md, subagent report, URL per claim)

# 94. Beryl (strommach) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output, CI run or file seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD "feat(index,cli): add nixpkgs channel switching (--channel and --rev)", 2026-11-25T04:32Z
(`gh api repos/strommach/beryl/commits`).

## 1. What it is, who runs it, why

- Repo description: "a package manager compatible with nix but with no .nix" (`gh api repos/strommach/beryl`).
- README: "A Lua-driven, `/nix/store`-compatible package manager and dev-shell tool." It "implements the purely
  functional deployment model from Eelco Dolstra's The Purely Functional Software Deployment Model (2006) while
  maintaining **100% binary and store compatibility with the Nix ecosystem**. You write clean, imperative-friendly build
  definitions and dev-shell manifests in Lua 5.4, Bash, and Makefiles -- and seamlessly pull prebuilt dependencies from
  `cache.nixos.org` without writing a single line of the Nix expression language."
  (https://github.com/strommach/beryl/blob/main/README.md)
- Who: one person, `strommach` (account created 2024-07-28, 22 public repos; `gh api users/strommach`). Contributors API:
  `strommach 24` (`gh api repos/strommach/beryl/contributors`).
- How long: all 24 commits are on 2026-11-25 between 02:18Z ("initial commit") and 04:32Z -- about two hours, a
  workspace of six crates plus mdBook docs (`gh api repos/strommach/beryl/commits`). Nothing pushed since
  (`pushed_at` 2026-11-25T04:38Z). **MEASURED.**
- AI disclosure: no Co-Authored-By/Claude/Codex/Copilot/"generated" string in any commit message (checked). The pace
  (a full store, daemon client, Lua evaluator, builder and docs in ~2 h) suggests generated code (ASSUMED).
- Why beyond the tagline: not found.

## 2. Architecture

From README and `docs/src/` (SELF-REPORTED; file tree MEASURED via `gh api repos/strommach/beryl/git/trees/main?recursive=1`):

- **Replaces the Nix language and evaluator** with Lua 5.4 (`mlua` 0.12). `pkg.lua` returns `beryl.derivation({...})`,
  compiled to ATerm `.drv` "including recursive `hashDerivationModulo`". `beryl.lua` defines dev shells.
- **Store layer**: Nix-format paths in `/nix/store`. Two modes:
  - `LocalStore` (`--store <dir>`): its own SQLite with `ValidPaths`, `Refs`, `DerivationOutputs` tables, "Runs
    completely unprivileged with zero Nix installation required."
  - `DaemonStore` (`--daemon`): "Speaks the `nix-daemon` worker protocol over `/nix/var/nix/daemon-socket/socket`
    (`EnsurePath`, `AddTextToStore`, `BuildPaths`, `AddIndirectRoot`, `QueryPathInfo`)".
- **Nix formats come from a third-party crate**: `nix-rs-compat = 0.1.2` (workspace `Cargo.toml`). crates.io: created
  2026-10-01, description "Nix formats and protocol codecs for nix-rs, derived from Snix nix-compat", 155 downloads,
  repo https://github.com/SINGH-RAJVEER/nix-rs (`https://crates.io/api/v1/crates/nix-rs-compat`). **MEASURED.** So the
  byte-compat claim rests on a 2-month-old, low-use port of Snix's `nix-compat`.
- **nixpkgs resolution** (`docs/src/concepts/nixpkgs-resolution.md`), three tiers:
  1. `beryl.lock` (TOML, `(system, attr)` -> store path).
  2. Hydra: `https://hydra.nixos.org/job/nixpkgs/trunk/<attr>.<system>/latest`, then checks the narinfo signature on the
     cache. I fetched that URL for `ripgrep.x86_64-linux`: Hydra answers **301 to `nixpkgs/unstable`**, which then returns
     JSON with `buildstatus 0` and `/nix/store/ma45yy5f...-ripgrep-16.0.0`. **MEASURED.** Note "latest" is the latest
     successful Hydra build of that one job, so two attrs can come from different nixpkgs revisions (ASSUMED from how
     Hydra's `latest` works; not tested here). Unfree packages are not on Hydra (ASSUMED).
  3. `nix eval --raw <flake>#legacyPackages.<system>.<attr>.outPath` if `nix` is on PATH, or when a custom `--rev` is
     pinned.
- **Builder**: local builds in "isolated directories with stripped environments and best-effort Linux `CLONE_NEWUSER |
  CLONE_NEWNET` namespaces (or Nix's full sandbox when using `--daemon`)"; Aho-Corasick reference scan for runtime
  closures.
- **Profiles/GC**: symlink-farm generations, `beryl rollback`, mark-and-sweep `beryl gc` for LocalStore; with `--daemon`
  it registers indirect GC roots.
- No system layer, no module system, no services, no activation.

## 3. Install / use

No releases, no tags (`gh api repos/strommach/beryl/releases` empty). Not in nixpkgs: `pkgs/by-name/be/beryl/package.nix`
on nixpkgs master is 404 (curl) and `all-packages.nix` has no `beryl` line (rg). The repo has no `package.nix`; its
`flake.nix` only defines a devShell hardcoded to `system = "aarch64-linux"`. **MEASURED.**
Build from source (`docs/src/getting-started/installation.md`):

```bash
nix develop            # optional dev shell
cargo build --release
cargo install --path crates/beryl-cli
cargo test --workspace
```

CLI (README):

```bash
beryl init rust --direnv
beryl develop
beryl build ./pkg.lua
beryl install nixpkgs#ripgrep
beryl --daemon install ./pkg.lua
beryl shell openssl zlib
beryl lock ripgrep fd
beryl update --channel nixos-25.05
beryl rollback
beryl gc
```

## 4. Compatibility

- **Nix implementations**: the daemon mode targets the "C++ `nix-daemon`" (store-compatibility doc). Lix, Determinate:
  not mentioned. Which worker-protocol version it speaks: not found in the docs.
- **nixpkgs channels**: mapping in the resolution doc -- `nixos-unstable`/`nixpkgs-unstable` -> Hydra `nixpkgs/trunk`;
  `nixos-XX.YY` -> Hydra `nixos/release-XX.YY` (`nixpkgs.<attr>.<system>`); `nixpkgs-XX.YY-darwin` -> Hydra
  `nixpkgs/nixpkgs-XX.YY-darwin`. SELF-REPORTED; only the trunk path was probed (it redirects, above).
- **Platforms**: Linux. macOS sandbox/APFS store is an unchecked roadmap item ("[ ] macOS Sandbox & APFS Store Support").
- **What tests/CI demonstrate**: there is **no `.github/` directory** and `gh api repos/strommach/beryl/actions/runs`
  returns `total_count 0`. Unit/integration test files exist (`crates/*/tests/*.rs`, e.g. `compat_tests.rs`,
  `daemon_store_tests.rs`), and the docs say daemon tests "skip cleanly if no `nix-daemon` is running". Nothing shows
  they have ever passed. **MEASURED** (absence of CI); test results UNKNOWN.

## 5. Features, limitations, maintenance

- Features: Lua derivations, flake-like dev shells with templates (rust, c, cpp, python, node, web, java, go, minimal),
  direnv export, lockfile, fetching closures and verifying narinfo signatures, `beryl eval --aterm` to inspect `.drv`.
- Limitations: no way to override nixpkgs packages (you only get binary outputs by attribute, or `nix eval` fallback);
  Hydra-latest resolution is not a coherent nixpkgs snapshot (ASSUMED); no macOS; no CI; single 2-hour code drop.
- Maintenance: 0 stars, 0 forks, 0 open issues, 24 commits, all on one day, no activity in the 12 days since
  (`gh api repos/strommach/beryl`). **MEASURED.**

## 6. License

MIT (`LICENSE.txt`, "Copyright (c) 2026 strommach"; `gh api repos/strommach/beryl` -> `MIT`).

## 7. When to pick it / when not

Pick it when: you want to read a compact Rust example of narinfo verification, NAR unpacking, a nix-daemon worker client
and Lua-to-ATerm compilation. As a reference, not a tool.

Do not pick it when: anything depends on it. No CI, no releases, no users, one-day code drop, and its Nix-format core
is a young third-party port. The "100% binary and store compatibility" headline is unverified.

## Gaps

- Whether any test passes: no CI and I did not build or run it (read-only rule). UNKNOWN.
- nix-daemon worker-protocol version and Lix/Determinate daemon compatibility: not found.
- Did not read `daemon.rs` or `evaluator.rs` line by line; architecture is from README/docs plus the file list.
