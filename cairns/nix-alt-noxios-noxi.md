+++
name = "nix-alt-noxios-noxi"
description = "noxios / noxi -- reimpl (+ planned OS), last commit 2026-12-05: \"NixOS-derived operating system and Rust Nix-compatible package manager\". The plan is \"qualify the drop-in package manager first, then build the OS on"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "reimpl-planned-os"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# noxios / noxi

class: reimpl (+ planned OS) | report status: active, preview | runnable CLI: yes (`noxi`, preview) | in nixpkgs: no

live repo status, read 2026-12-08T04:00:40Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-05T05:48:01Z", "last_commit": "2026-12-05T05:40:01Z", "default_branch": "main", "stars": 1, "fork_of": null, "license": "GPL-3.0"}`

## discovery report entry

- **URL:** https://github.com/SINGH-RAJVEER/noxios
- **Language / license:** Rust, GPL-3.0.
- **Status:** active. Last commit 2026-12-05 (GH API).
- **What:** "NixOS-derived operating system and Rust Nix-compatible package manager". The plan is "qualify the drop-in package manager first, then build the OS on it". The `noxi` preview "evaluates pure expressions and does not replace `nix`" (README).

## deep dive (20-noxios.md, subagent report, URL per claim)

# 20. noxios / noxi

All facts were fetched on 2026-12-08 UTC through `gh api` or raw.githubusercontent.com. Labels: **MEASURED** means a test or benchmark output exists that I could inspect. **SELF-REPORTED** means only the project's prose says it. **CONFIRMED** means I checked it this session against the API or CI.

## 1. What it is, who runs it, why

- Repo: https://github.com/SINGH-RAJVEER/noxios. It was formerly `SINGH-RAJVEER/nix-rs`: `gh api repos/SINGH-RAJVEER/nix-rs` resolves to `SINGH-RAJVEER/noxios`.
- GitHub description: "NixOS-derived operating system and Rust Nix-compatible package manager" (`gh api repos/SINGH-RAJVEER/noxios`).
- Maintainer: one person. Rajveer Singh (`SINGH-RAJVEER`) holds all 569 commits (`gh api repos/.../contributors`). There is no org or company backer.
- Why it exists, from PLAN.md (https://github.com/SINGH-RAJVEER/noxios/blob/main/PLAN.md):
  > "First deliver noxi as a 100% drop-in replacement for the supported CppNix release. Then build a NixOS-derived operating system whose default package manager is that qualified Rust implementation. The OS includes a CLI, TUI, and GPUI-based Settings GUI backed by the same operations."
  > "The phrase "100% compatible" is a release gate, not a claim about the current code."
- From the README (https://github.com/SINGH-RAJVEER/noxios/blob/main/README.md):
  > "The `noxi` preview evaluates pure expressions and does not replace `nix`."
  > The docs "are design specifications, not statements that the current workspace already implements the behavior."
- The plan also covers fleets, Kubernetes, a devenv equivalent, Secure Boot and a Settings GUI (PLAN.md and the docs/ index in the README). That is a very large scope for one person.

## 2. Architecture

- Language: Rust. The workspace has 16 crates (`noxi-eval`, `noxi-compat`, `noxi-store`, `noxi-build`, `noxi-daemon`, `noxi-commands`, `noxi-flake`, `noxi-system`, `noxi-cli` and others), listed in docs/distribution.md.
- **The core is copied from Snix, not written from scratch.** `crates/noxi/PROVENANCE.md` says: "The crates in this directory are copied from Snix … Revision `22ca63bdb71c221001526304eca934385fb47c26` (2026-09-24). Copied on 2026-09-25."
  - The evaluator is `noxi-eval`, from upstream `snix-eval`: "Nix language parser, compiler and bytecode VM, with the pure builtins".
  - The formats and protocols crate is `nix-compat` (`noxi-compat`).
- What was not taken from Snix, per PROVENANCE.md: castore/store, build, nar-bridge and nix-daemon. Reason given: "noxi has to own the CppNix `/nix/store` layout and SQLite database." The store, builder and daemon are therefore project-written. They are labelled "Experimental local store" and "Experimental local sandboxed derivation builder" in the crate table in docs/distribution.md.
- Parts reimplemented:
  - evaluator (Snix-derived)
  - local store on the CppNix layout plus SQLite, including GC
  - sandboxed builder
  - worker-protocol daemon (`nix-daemon`)
  - legacy CLIs (`nix-instantiate`, `nix-build`, `nix-store`, `nix-env`, `nix-shell`, `nix-collect-garbage`, `nix-copy-closure`, `nix-hash`) and part of the `nix` command
  - flakes and fetchers
  - binary cache substitution and upload
  - its own `noxi system` and `noxi snapshot` commands
- The source for this list is docs/distribution.md, "Provisional VM replacement package": "eleven real executables … `nix-channel` and `nix-prefetch-url` remain explicit exit-127 placeholders. They do not delegate to CppNix."
- Reference target: CppNix 2.35.2, commit `2c73b59…`, on x86_64-linux (docs/compatibility-matrix.md).

## 3. Install / use (copied from their docs)

The README (https://github.com/SINGH-RAJVEER/noxios/blob/main/README.md) gives:
```sh
cargo install --path crates/noxi-cli --locked
noxi eval --expr '1 + 2'
```
From a checkout: `nix run . -- eval --expr '1 + 2'` (README).

docs/distribution.md says:
- "The repository flake exposes `packages.x86_64-linux.noxi`, `packages.x86_64-linux.default`, and an app".
- For NixOS or Home Manager: "add `inputs.noxi.packages.${pkgs.system}.noxi` to `environment.systemPackages`". "The system's existing `nix` and `nix-daemon` stay in place."

The binary cache, from docs/distribution.md:
```nix
nix.settings = {
	extra-substituters = [ "https://noxios.cachix.org" ];
	extra-trusted-public-keys = [ "noxios.cachix.org-1:sDINeeBObCrgzbHv5/VcgY/hkoNHRli9j44F+fbU9LE=" ];
};
```

The engine binaries (`nix-build` and the others) are not in the default package. Per docs/distribution.md, "Local engine commands", you build them with `cargo build -p noxi-commands -p noxi-daemon` and run them only against diverted stores (`--store local?root=...`).

Packaging:
- crates.io has `noxi-cli` 0.0.5 (created 2026-11-12, 47 downloads) and `noxi-eval` 0.0.5 (168 downloads), per the crates.io API.
- nixpkgs: `pkgs/by-name/no/noxi/package.nix` returns 404 on nixpkgs master, so it is not packaged there.
- Only x86_64-linux has flake outputs (docs/distribution.md).

## 4. Compatibility with CppNix: measured vs self-reported

**How the evidence is produced.**
- Comparison tests run noxi and a pinned CppNix 2.35.2 side by side. They are grouped into tiers: fast, store, daemon and system (VM).
- Results are written as machine-readable records and committed under `tests/compat-results/`.
- `docs/compatibility-evidence.md` is generated from those records, and `just compat-evidence-check` fails if the page is stale.

**What CI actually runs (CONFIRMED).**
- `.github/workflows/compat.yml` runs only the `fast` tier on push and PR. That tier is `cargo nextest run --workspace --all-features --profile fast`, i.e. format and fixture checks.
- The `store` and `daemon` tiers, which hold all the comparisons against the real CppNix, run only on `workflow_dispatch`.
- `gh api "repos/SINGH-RAJVEER/noxios/actions/runs?event=workflow_dispatch"` returns `total_count: 0`. **No reference-comparison tier has ever run in GitHub CI.**
- Every store, daemon and VM result was therefore run on the author's machine and committed. These are inspectable artifacts (MEASURED, locally). They are not reproduced by independent CI.
- Latest CI run, 2026-12-05 on main: the "Compatibility harness tiers" `fast` job succeeded and `store` and `daemon` were skipped. "Build cache and crate releases" **failed** at the "Publish missing crate versions and verify registry" step (run 47485659229).

**Per-area status (docs/compatibility-matrix.md plus the committed records).**

| Area | Claim | Label |
|---|---|---|
| Language | "All 466 active copied language fixtures match … live CppNix 2.35.2 in the 2026-11-16 debug and release runs". The 10,210-case generated differential first found 607 discrepancies (2026-11-14), then "all 10,210 cases match … in the 2026-11-16 run". Evidence page, row "Nix language and evaluator", set `2026-11-25-84915f32-store`: 1092 pass, 0 fail, 1 unrun. | MEASURED locally; records committed; not CI |
| Copied CppNix functional suite | "65 pass under both in the 2026-11-25 run, 137 are noxi gaps, 10 are reference/harness anomalies" (out of 214). | MEASURED locally. **Most upstream functional tests fail.** |
| Fixture inventory | "156 pass, 1,516 table, 163 gap, 24 anomaly, 54 unrun". | MEASURED locally |
| nixpkgs eval | No whole-nixpkgs differential. `just nixos-paths` matches drvPaths for one qualification NixOS system, its VM and its Home Manager generation. "Flake entry points are unrun". | MEASURED locally, but tiny scope |
| Real flake output eval | Evidence page: "no recorded results". | Not measured |
| Daemon protocol | "All 37 pinned dispatch cases have handlers". `reference_worker_wire` compares exchanges at minors 1.18–1.38. Many items remain open. | MEASURED locally (daemon tier records exist, e.g. `2026-11-25-84915f32-daemon`) |
| NixOS activation | Disposable VM rounds on 2026-11-09: `nixos-rebuild` build, switch, boot, rollback and return to CppNix "pass with preloaded closures". `nixos-rebuild --flake` and "a fresh system closure built by noxi" are still open. | MEASURED locally (records `2026-11-09-*-vm-qualification`) |
| C/C++ libraries, installed OS, GUI | "Unrun" | Not measured |

**Bottom line.**
- There is a lot of real comparison machinery, and the docs are unusually candid about gaps.
- It is still far from drop-in. The project says so itself: Complete Nixpkgs/NixOS evaluation, writable stores, builds, and drop-in reference compatibility remain unqualified (crates/noxi/PROVENANCE.md).
- The evaluator's conformance is mostly inherited from Snix's `snix-eval` plus local fixes.

**Performance (docs/performance-benchmarks.md, "Initial local results").**
- The runs were synthetic, at scale 64, on 2026-10-11 on an AMD Ryzen AI 9 HX 370, "host was shared, affinity/frequency were uncontrolled".
- Examples: version dispatch 1.3 ms vs CppNix 18.7 ms. Recursive 64 MiB import 254.7 ms vs CppNix 120.5 ms, i.e. noxi slower.
- The authors say these "establish local mechanism evidence, not release qualification".
- The raw data lives under `target/benchmarks/…`, which is not in the repo tree.
- Label: MEASURED locally, raw samples not published. No whole-system eval benchmark exists.
- The third-party iets benchmark does not include noxi.

## 5. Features, limitations, maintenance

**Features (as documented).**
- `noxi system` and `noxi snapshot` (native rebuild with a per-rebuild journal).
- A local ML-DSA-65 signing pilot. Latest commit: "feat(cache): pilot local ML-DSA-65 signing and verification", 2026-12-05.
- CppNix byte-compatible binary cache upload in five compressions (compatibility matrix, "Binary caches" row).

**Limitations.**
- The preview `noxi` binary only evaluates pure expressions and "cannot replace `nix.package`" (docs/distribution.md).
- x86_64-linux only.
- Darwin and aarch64 are explicitly future work.
- The engine commands are unreleased and meant for diverted stores and disposable VMs only.

**Maintenance.**

| Metric | Value | Source |
|---|---|---|
| Created | 2026-09-25 | API |
| First commit | 2026-09-24, "test: import CppNix 2.36.0 reference suite" | API |
| Last push | 2026-12-05 | API |
| Commits on main | 569 | API commits Link header |
| Contributors | 1 | API |
| Stars / forks | 1 / 0 | API |
| Issues | 0 open, 0 total | `search/issues` |
| PRs | 1 open, 4 total, all by the author. #3 is "Publish the CLI as the noxi crate and rename the site to NoxiOS" | API |

Recent commit cadence: a burst on 2026-11-26, then 2026-12-04 and 2026-12-05.

**AI usage.**
- I found no disclosure. `rg` over the last 100 commit messages for co-authored/codex/claude/gpt/llm/copilot matched nothing.
- `AGENTS.md` exists, a two-line agent-instruction file, which suggests agent use but is not a disclosure.
- The GitHub code search for more terms hit the rate limit after "codex" (0 hits). UNKNOWN beyond that.

## 6. License

- GPL-3.0 (GitHub API `license.spdx_id`).
- NOTICE: "The noxi executables are distributed under the GNU General Public License, version 3 only". Snix-derived code is GPL-3.0-only.
- Bundled Nix expressions and test fixtures copied from CppNix keep LGPL-2.1-or-later (PROVENANCE.md).
- On crates.io, `noxi-cli` 0.0.5 still shows Apache-2.0. The docs say "GPL-3.0-only from the next version" (docs/distribution.md and the crates.io API).

## 7. When to pick it / when not

- **Pick it** to study a single-author attempt at a full CppNix-compatible stack (store, daemon, builder) on a Snix-derived evaluator. Its compatibility matrix and evidence-record format are a good template for how to qualify a drop-in.
- **Do not pick it** for any real use today:
  - The shipped binary is a pure-expression evaluator.
  - The engine is unreleased.
  - 137 of 214 upstream functional tests are noxi gaps.
  - Reference comparisons have never run in CI.
  - There is one maintainer, and the OS ambitions are huge.

## Gaps

- I did not open individual `nextest.jsonl` records to recount the pass numbers. I relied on the generated `docs/compatibility-evidence.md` and the matrix prose.
- I did not read docs/verification.md in full: I only followed the matrix references to it.
- The AI-disclosure search was cut short by the GitHub code-search rate limit.
- I did not verify that the noxios.cachix.org cache serves anything.
- No Discourse or other announcement thread found. I only ran the discovery report's Discourse searches and did not search further.
