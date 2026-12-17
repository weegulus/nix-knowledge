+++
name = "nix-alt-snix"
description = "Snix -- reimpl, last commit 2026-12-07: \"a modern Rust re-implementation of the components of the Nix package manager\". The long-run aim is a \"Nixpkgs-compatible alternative to NixOS/nix\". C"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# Snix

class: reimpl | report status: active | runnable CLI: yes (`snix-cli`, `snix-store`) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:37Z via forgejo api: `{"how": "forgejo api", "archived": false, "updated_at": "2026-12-07T13:25:19Z", "default_branch": "canon", "stars": 25}`

## discovery report entry

- **URLs:** https://git.snix.dev/snix/snix, https://snix.dev, about page https://snix.dev/about/, announcement https://snix.dev/blog/announcing-snix/
- **Language / license:** Rust, GPLv3 (snix.dev/about).
- **Status:** active. Forgejo API `archived=false`, last commit `6a89bb9214` 2026-12-07T13:24:59Z.
- **What:** "a modern Rust re-implementation of the components of the Nix package manager". The long-run aim is a "Nixpkgs-compatible alternative to NixOS/nix". Components:
  - snix-[ca]store (gRPC, FUSE/virtiofs)
  - nar-bridge
  - snix-boot
  - snix-cli (evaluator CLI + REPL)
  - snixbolt (WASM)

  Source: snix.dev/about.
- **Compatibility:** "There is no full-featured drop-in replacement for Nix on your machine yet". APIs are unstable.
- **Origin:** fork of Tvix, March 2025, over a "tug-of-war between differing priorities", CI/onboarding/infrastructure disagreements (announcement).
- **Funding:** NLnet.
- **nixpkgs:** no `snix`/`snix-cli` attr. Discourse has "[Nix@NGI] Snix packaged for NGI Forge" (https://discourse.nixos.org/t/nix-ngi-snix-packaged-for-ngi-forge/79878, title via search API).
- **Forks (GH API):**
  - cachix/snix "Our development fork" (2025-12-02)
  - anthropics/snix "Mirror of Snix" (2026-10-07)
  - mschwaig/snix (for laut, 2025-05-05)
  - codedownio/snix (2026-07-04)
  - PsychoLlama/snix (WASM patches, 2026-10-22)
  - GavBog/snix (determinism / zkvm, 2026-07-12)
  - wyattgill9/snix (2026-05-31)
  - Notarin/snix (2026-04-30)
- **Benchmarks:** thomasjm/snix-eval-bench (2026-07-11). Mic92/nixican-standoff measured snix 4.59x slower than Nix on one eval (README).

## deep dive (16-snix.md, subagent report, URL per claim)

# 16. Snix -- deep dive

Researched 2026-12-07. Every claim cites a URL or API path fetched that session. Labels: **MEASURED** means a test or
benchmark result I could read. **SELF-REPORTED** means the project's own prose. **DERIVED** means I counted it from the
repo tree or a config file. **ASSUMED** means my inference.

Pinned sources:

- Forgejo `snix/snix`, branch `canon`, HEAD `6a89bb9214`
  - Authored 2026-12-05 by Florian Klink, "fix(castore/composition): fix docstring"
  - From `https://git.snix.dev/api/v1/repos/snix/snix/commits?sha=canon&limit=5`
- Raw file base: `https://git.snix.dev/snix/snix/raw/branch/canon/<path>` (below, `R/<path>`).
- Full tree: `.../git/trees/canon?recursive=1`, paginated, 2867 entries.

## 1. What it is, who runs it, why

- "Snix is a modern Rust re-implementation of the components of the Nix package manager" (`R/README.md`,
  `R/web/content/about.md`).
- Long-run aim: "a Nixpkgs-compatible alternative to [NixOS/nix] with respects to evaluation and building Nix expressions
  & systems" (about.md).
- Status, quoted from about.md:
  - "Snix still is in its early stages of development. None of our current APIs should be considered stable in any way."
  - "There is no full-featured drop-in replacement for Nix on your machine yet."
- Why it exists, from "Announcing Snix", 2025-03-16 (`R/web/content/blog/2025-03-16-intro/index.md`):
  - "For a long time now, Tvix development has been a bit of a tug-of-war between differing priorities. The TVL
    community's side project, or Tvix as an end in its own right. The evaluator front and center, or castore as the major
    innovation."
  - The post lists onboarding pain: cloning the whole monorepo, an SSO that was "somewhat neglected", and patches sent by
    email.
  - It lists CI conflicts: "TVL overrides Nix to their 2.3 fork", and Tvix tests "frequently get disabled" on nixpkgs
    bumps.
  - "The fork will ... unblock some long-deadlocked decisions on the future of Tvix development."
- **Who runs it:** Florian Klink (flokli) is the dominant committer (section 5). He was also Tvix's top contributor
  (1335 commits on the Tvix mirror).
- **Funding:** NLnet, project "Snix-Store_Builder" (https://nlnet.nl/project/Snix-Store_Builder/, linked from about.md),
  NGI0 Core Fund. The 2026-11-30 update also thanks Secunet for sponsoring the binary-cache work
  (`R/web/content/blog/2026-11-30-update/index.md`).

## 2. Architecture

Component overview, from `R/web/content/docs/components/overview.md`:

- **snix-castore:** "a content-addressed data storage / syncing engine. It uses a merkle structure to store filesystem
  trees, as well as a chunked blob storage for individual file contents. It is not Nix-specific."
- **snix-store:** "a Nix store implementation using `snix-castore` for the underlying data structure. It only stores
  metadata like store path names, nar hashes, references, signatures etc". It can host gRPC, copy into a store, or "mount
  a store as a FUSE/virtiofs".
- **nix-compat:** Nix formats and protocols. It "does not depend on other Snix crates".
- **Builder:** "There currently exists an OCI builder, as well as gRPC server adapter and client implementations". The
  2026-11 update adds a Bubblewrap backend (below).
- **snix-eval:** "a bytecode interpreter evaluator ... constructs bytecode and provides a VM". Builtins are pluggable.
  IO goes through the `EvalIO` trait.
- **snix-glue:** store and builder builtins.
- **CLI:** "It currently is our vehicle to evaluate Nixpkgs and check for differences - it's not a replacement for
  `nix-build` or similar."
- **nar-bridge:** "a Nix HTTP Binary cache server endpoint (read-write), using `snix-[ca]store`".
- **snix-serde**, **snix-tracing**, and **snixbolt** (WASM).

What it reimplements against CppNix:

- **Evaluator:** yes (bytecode VM, inherited from Tvix).
- **Store:** yes, but its own castore model, not `/nix/store` plus SQLite. It can be exposed to Nix via nar-bridge, FUSE
  or virtiofs, or as a lower overlay layer.
- **Daemon protocol:** a partial `nix-daemon` server.
- **Builder:** OCI and Bubblewrap sandboxes.
- **CLI:** a multi-call `snix` dispatcher, not a `nix` clone.

### CLI layout

DERIVED from the `snix/cli/*` crates:

- `snix/cli/base` builds the binary `snix`. It looks up subcommands as `snix-{sub_cmd}` on `SNIX_LIBEXEC_PATH`, then `PATH`,
  then the executable's directory (`R/snix/cli/base/src/lib.rs`).
- The subcommand binaries are `snix-build`, `snix-castore`, `snix-castore-http`, `snix-derivation-show`, `snix-eval`,
  `snix-nar-bridge`, `snix-nix-daemon` and `snix-store`, each from its own `R/snix/cli/<x>/Cargo.toml`.
- `default-cli.nix` bundles them, with the `virtiofs` feature on Linux. Variants: `minimal-cli.nix`, `full-cli.nix`,
  `store-composition-cli.nix`.

### Recent architectural work

From the 2026-11-30 update:

- **Blob/chunk storage split:** "a longer 'sprint' involving ~80 CLs" (issue https://git.snix.dev/snix/snix/issues/93).
- **mTLS** for gRPC uploads. Their own CI cache https://cache.snix.dev runs on it, as does the cache.nixos.org
  fetch-through https://nixos.snix.store.
- **Daemon:** "Snix pretends to be `nix-daemon`, speaking the Nix Daemon protocol ... More operations are still needed
  to support the full use case."
- **Rootless Bubblewrap builder:** "so far has been able to build anything that was tested including(but not limited to)
  stdenv bootstrap, firefox, linux kernel". `vmTools.runInLinuxVM` works. Caveat issue #211 (auxiliary groups).
- **Concurrent builds:** a build scheduler that "inspects the build graph and builds independent builds concurrently".
- **Structured attrs:** `NIX_ATTRS_SH_FILE`/`NIX_ATTRS_JSON_FILE` and `unsafeDiscardReferences`.

### Fork history

See [15-tvix.md](15-tvix.md) section 2.

1. Snix infra was initialised 2025-01-06 (`a52ea3675c`).
2. Rename commit `36e4d017f5` "chore(snix): s/tvix/snix/" on 2025-03-16.
3. Tvix then deleted castore, store, build, nar-bridge, nix-daemon and boot (2025-05), pointing users to Snix.

Snix's git history keeps the Tvix commits. The oldest of the 1500 fetched commits is `3491a7e679` (2025-02-19)
"refactor(tvix/castore): ...".

## 3. Install and use

- **nixpkgs:** no `snix` package. `pkgs/by-name/sn` has only `snixembed` (unrelated), and nixpkgs code search for `snix`
  hit only `disnix*`, `snixembed` and others.
- **crates.io:** `nix-compat`, `snix-eval` and `snix-castore` exist only as `0.0.0-pre` name placeholders, all dated
  2025-03-16 (crates.io API). Docs: "We do not publish to crates.io yet" (`R/web/content/docs/guides/use-as-library.md`).
- **Build from source.** Copied from `R/web/content/docs/guides/building.md`:

  ```bash
  git clone https://git.snix.dev/snix/snix.git
  direnv allow            # dev shell, then cargo build
  nix-build -A snix.cli.default-cli
  # or: mg build //snix/cli:default-cli
  ```

  `snix/cli/default-cli.nix` exists at HEAD (tree), so the documented attr path matches the tree. ASSUMED that it
  evaluates. I did not run it.
- **CI binary cache**, from building.md:

  ```nix
  nix.settings.trusted-public-keys = [ "cache.snix.dev-1:miTqzIzmCbX/DyK2tLNXDROk77CbbvcRdWA4y2F8pno=" ];
  nix.settings.substituters = [ "https://cache.snix.dev" ];
  ```

  "there's no guarantees on paths being available".
- **As a library:** `nix-compat = { git = "https://git.snix.dev/snix/snix.git" }` (use-as-library.md).
- **NGI Forge:** "[Nix@NGI] Snix packaged for NGI Forge" (2026-09-01,
  https://discourse.nixos.org/t/nix-ngi-snix-packaged-for-ngi-forge/79878.json). App page https://ngi.nixos.org/app/snix
  is a JS app; the HTML has no content.
  - Recipe: `ngi-nix/forge` `recipes/pkgs/snix/recipe.nix`. It pins `rev=6e990352dd1fe25248a9b47ca61e5b90cc829faf`
    (2026-08-17), version `0.1.0`, and builds `snix/` with the rust builder.
  - The recipe says `license = lib.licenses.mit`, which **contradicts** Snix's GPL-3.0 (see section 6).
  - The forge flake exposes recipes under `packages.${system}` (forge `flake.nix`). The exact attr, for example
    `github:ngi-nix/forge#snix`, is ASSUMED, not verified.
- **Usage examples**, from the local-overlay guide `R/web/content/docs/guides/local-overlay.md`:

  ```bash
  snix store daemon
  snix store mount /path/to/mount
  snix nix-daemon -l /tmp/snix-daemon.sock --unix-listen-unlink
  ```

  Evaluator: `snix-eval -E '1 + 2 * 3'` (forge app test script). Flags include `--strict`, `--raw`, `-I`,
  `--drv-dumpdir`, `--hashed-mirrors`, plus store and build service addresses (`R/snix/cli/eval/src/args.rs`).
- **Browser:** snixbolt at https://bolt.snix.dev (HTTP 200).

## 4. Compatibility with CppNix

### Language conformance

**DERIVED + CI-defined:**

- **Legacy suite.** `snix/eval/src/tests/nix_tests/` has 62 `eval-*.nix` passing and 8 in `notyetpassing/`:
  - `eval-fail-fromTOML-timestamps`
  - `eval-okay-attrs6`
  - `eval-okay-autoargs`
  - `eval-okay-floor-ceil`
  - `eval-okay-fromTOML-timestamps`
  - `eval-okay-import`
  - `eval-okay-overrides`
  - `eval-okay-replacestrings`

  `snix_tests/` adds 244 own `.nix` files, with 6 `.nix` in `notyetpassing/`. Tree counts.
- **New implementation-agnostic suite.** `contrib/nix-language-test-suite/`, described in the Nov 2026 update and
  `R/contrib/nix-language-test-suite/README.md`. Each case is `.nix` + `.kdl` + `.exp`/`.err`.
  - 260 `.kdl` cases.
  - The Snix runner's `src/snix/skip.toml` lists **22 known-failing cases**, so ~238/260 (~92%) are expected to match.
    The runners "still execute skipped cases", and a skipped case that starts passing fails CI.
  - For comparison, CppNix-family runners skip: `nix_2_3` 16, `lix_latest` 6, `nix_latest` 1.
  - Snix's skips include:
    - path concat/interpolation not rejecting string context
    - `attrpath-merge-*` (3)
    - `parseFlakeRef` missing `dir`
    - several `unsafeGetAttrPos` cases "Not implemented yet"
    - `scope/dup-inherit` (Snix only warns)
    - `pathExists` symlink resolution
- **Upstream lang tests vs CppNix.** `snix/verify-lang-tests/default.nix` runs `nix_tests` and `snix_tests` against
  `nix_2_3` and `nix_latest_verified = pkgs.nixVersions.nix_2_34` (file).
- The update says the old suite "was based on the upstream functional tests from Nix 2.3".
- Caveat: I could not read CI pass/fail. Forgejo commit status for HEAD is empty, and Buildkite (buildkite.com/snix) is a
  JS app. Merged commits carry `Tested-by: besadii` (HEAD commit message). ASSUMED to mean CI passed before merge.

### nixpkgs evaluation

**CI-defined, SELF-REPORTED outcome:** `R/snix/cli/eval/default.nix` defines CI targets (`meta.ci.targets`). Each
compares `snix-eval`'s output path string against the CI evaluator's `pkgs.<attr>`:

- `eval-nixpkgs-stdenv-drvpath`, `eval-nixpkgs-stdenv-outpath`
- `eval-nixpkgs-hello-outpath`
- `eval-nixpkgs-firefox-outpath`, `eval-nixpkgs-firefox-drvpath`
- `eval-nixpkgs-cross-stdenv-outpath`, `eval-nixpkgs-cross-hello-outpath` (aarch64)
- `eval-nixpkgs-nixos-graphical-installer-drvpath` and `-outpath` (`nixos/release.nix` `iso_graphical`)

There is no full-nixpkgs comparison. Issue #164 "cross-check nixpkgs evaluation with Nix/Lix" (open): "We currently
evaluate a few attrpaths in nixpkgs ... We however don't have something evaluating all of nixpkgs".

### Performance

**MEASURED by third parties:**

- **Mic92/nixican-standoff** (README; repo pushed 2025-09-17). `toString firefox`, single core (`taskset -c 0`):
  - snix-cli 0.1.0: 13.396 s
  - Lix 2.94.0-devpre: 4.145 s
  - Nix 2.32.0pre: 2.919 s
  - snix = "4.59 ± 1.98" times Nix
- **thomasjm/snix-eval-bench** (README, i9-11900H, 2026-07-10). It requires byte-identical drv paths before timing.
  - Env bench (~40 packages): cppnix 802.7 ms, snix-canon 2.736 s (3.41x).
  - NixOS system eval: cppnix 2.766 s, snix-canon 20.491 s (**7.41x**).
  - An optimisation branch (codedownio/snix `vm-force-fastpath`) gets 2.67x and 4.58x.
- Open issue #25: "eval for python310Packages.h5py is at least 100x slower than cppnix".

### Store, daemon and derivation compatibility

- **Daemon protocol.** `nix-compat` speaks worker protocol 1.37 (`PROTOCOL_VERSION = ProtocolVersion::from_parts(1, 37)`)
  and accepts clients from 1.10 up (`R/snix/nix-compat/src/nix_daemon/worker_protocol.rs`).
  - The handler parses these ops (`.../nix_daemon/handler.rs`): IsValidPath, SetOptions, QueryPathInfo,
    QueryPathFromHashPart, QueryValidPaths, QueryValidDerivers, QueryReferrers/QueryRealisation, AddMultipleToStore,
    AddToStoreNar, BuildPaths, BuildPathsWithResults, BuildDerivation, QueryMissing, EnsurePath,
    QueryDerivationOutputMap, NarFromPath, AddTempRoot, AddIndirectRoot. Anything else gets "Operation ... is not
    implemented".
  - **Snix's daemon backend** (`R/snix/nix-daemon/src/lib.rs` at HEAD) is narrower:
    - Not implemented: BuildPathsWithResults, BuildDerivation, QueryMissing, QueryDerivationOutputMap.
    - `build_paths` returns `Ok(())` without building.
    - `add_temp_root`/`add_indirect_root` only log "snix do not support those yet".
  - **Net:** it works as a metadata and NAR backend under Nix/Lix (for example as an overlay lower store), not as a build
    daemon. CONFIRMED from source.
- **Standalone daemon.** Issue #90 (open): running it end to end needs 3 processes (store daemon, FUSE mount,
  nix-daemon).
- **Eval store.** Issue #162 (open) asks whether Snix can serve as `nix eval --eval-store`. Unanswered.
- **Binary caches.** nar-bridge serves the Nix HTTP binary cache protocol, read and write. It is in production for
  cache.snix.dev and nixos.snix.store (Nov update).
- **Derivations.** `nix-compat` reproduces drv/out path hashing. The nixpkgs CI targets above check it, including the
  NixOS ISO drvPath. Structured attrs are supported (Nov update).

## 5. Features, limitations, issues, maintenance

### Features

- castore dedup, chunked blobs, store composition.
- FUSE/virtiofs store mounts.
- `snix-boot` microVMs.
- nar-bridge binary cache.
- OCI + rootless Bubblewrap builders with concurrent scheduling.
- mTLS gRPC.
- OpenTelemetry tracing.
- WASM evaluator.

### Known gaps

Open issues, from `.../issues?state=open&type=issues`:

- #126 "implement `builtins.fetchGit` / `builtins.fetchTree`". Body: "Currently developed in a downstream PR at
  https://github.com/cachix/snix/pull/1". So no git fetchers and no flakes in the evaluator. ASSUMED that this blocks
  flakes, since flakes need fetchTree.
- #127 "implement `builtins.fetchClosure`"
- #155 "Fixed-output derivations fail to build in oci builder"
- #177 "Detect reference cycles in multi-output derivations"
- #224 "`builtin:fetchurl` handling code doesn't honor proxy env vars"
- #208 "snix repl: panic on nested evaluated error thunk"
- #120 "framing ambiguity in daemon protocol interfaces"
- #102 "`NixDeserializer` for `Vec<T>`'s length is attacker-controlled"
- #17 "store: fix virtiofs on MacOS"

### Maintenance

All MEASURED:

- **Forgejo repo** (`/api/v1/repos/snix/snix`): `archived: false`, 25 stars, 10 forks, **124 open issues**, created
  2025-01-06.
- **Code review** is on Gerrit, https://cl.snix.dev. Gerrit REST shows **58 open changes** and **62 merged in the last
  30 days** (`/changes/?q=status:open+project:snix`, `...status:merged+after:2026-11-07`).
- **Commits since 2025-12-07:** 933 from 20 author names.
  - Florian Klink 643 (69%)
  - Brian Olsen 86
  - Vladimir Fetisov 85
  - Ilan Joselevich 36
  - Vova Kryachko 16
  - Andreas Rammhold 15
  - a-kenji 12
  - edef 11
  - others ≤6
  - Snix Forgejo commits API, 1500 commits paginated.
- **Bus factor:** one person makes about two-thirds of commits. ASSUMED risk.
- **Downstream forks** (from the discovery report, GH API): cachix/snix, anthropics/snix, mschwaig/snix, codedownio/snix,
  PsychoLlama/snix, GavBog/snix and others. Dependents seen include tsnix, nixlang-esp32 and nix-redox (discovery #62,
  #63, #106).

## 6. License

- Crates: GPL-3.0. Protobuf definitions: MIT. "Other tooling in this repository might be licensed differently"
  (`R/README.md`). `snix/LICENSE` is GPLv3 (fetched).
- `snix/verify-lang-tests/default.nix` carries `SPDX-License-Identifier: LGPL-2.1-only` because it derives from
  NixOS/nix `lang.sh`.
- The NGI Forge recipe's `license = lib.licenses.mit` is wrong for the crates. Flag it if consuming that package.

## 7. When to pick it / when not

Pick it:

- **Content-addressed store infra:** a dedup'd binary cache (nar-bridge on castore), lazily-substituting FUSE/virtiofs
  stores, microVM boot from a store, or an overlay lower store under existing Nix. This is the most production-exercised
  part (cache.snix.dev, nixos.snix.store).
- **Rust libraries for Nix formats:** `nix-compat` for ATerm drvs, NAR, narinfo, store paths and daemon wire types. Pin by
  git rev, since there are no crates.io releases.
- **Embedding an evaluator in Rust**, if GPL-3.0 is acceptable and 3-7x CppNix eval time is fine.

Do not pick it:

- As a `nix`/`nixos-rebuild` replacement. Their own words: "no full-featured drop-in replacement".
- For flakes or `fetchGit`/`fetchTree` (issue #126 open).
- For eval-heavy workloads. Measured 3.4x to 7.4x slower than CppNix (2026-07), with NixOS module-system eval worst.
- As a build daemon for Nix clients. BuildDerivation/BuildPathsWithResults return "not implemented", and BuildPaths is a
  no-op at HEAD.

## Gaps

- **CI pass/fail for HEAD:** not read. Buildkite is a JS-rendered page and the Forgejo status API is empty. The lang-test
  percentages come from skip lists and `notyetpassing` dirs (intent), not observed runs.
- **NLnet project page** https://nlnet.nl/project/Snix-Store_Builder/: not fetched, so grant dates and amounts are
  unknown.
- **NGI Forge flake attr:** not verified. The app page is JS-only.
- **Gerrit merged count:** a single query capped at `n=500`. 62 is under the cap, so it should be exact.
- **Daemon build path:** I did not find whether `cli/nix-daemon`'s "add build service to state" (`e719246b7e`,
  2026-10-07) is wired to any BuildDerivation path. The `nix-daemon` crate's `build_derivation` still returns "not
  implemented" at HEAD.
