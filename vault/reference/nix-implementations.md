---
source: cairns/nix-implementations.md
tags: [nix, nixos, lix, determinate, fork, implementation, alternatives, finix, snix, tvix, guix, nix-implementations]
type: reference
status: migrated
verified: 2026-12-08
---

# nix-implementations

> Hub for every alternative to CppNix, NixOS and nixpkgs found on 2026-12-07 (131 confirmed, plus 32 adjacent, 15 NixOS spins, 16 unconfirmed): which are real choices, which are drop-in versus breaking, and the deciding fact for each. TESTED marks what was run locally.

Measurement basis (2026-12-07/08): the project list comes from a discovery pass with a live URL per project, and every repository's archived flag and last commit were re-read through the GitHub and Forgejo APIs (Tvix's site returned 403). TESTED rows were run on dumped binaries (cppnix 2.35.6, cppnix 2.36.0, lix 2.95.4, lix 2.96.0, Determinate main 59ec5e4, Nix Super b327961) and behaviour was run against an upstream control. Everything else comes from 45 deep-dive reports (URL per claim, measured versus self-reported labelled) and was NOT independently regrounded. Per-project detail lives in the `nix-alt-<name>` cairns; the big three are `nix-impl-cppnix`, `nix-impl-lix` and `nix-impl-determinate`.

## Switching between the big three

Switching between CppNix, Lix and Determinate is one line (`nix.package = ...`, or the Determinate module) and one line back. They are not a commitment. What actually breaks when you switch, TESTED:

- The pipe flag is `pipe-operators` on CppNix and `pipe-operator` on Lix; list both (`nix-pipe-operators`).
- `builtins.filterAttrs`, `builtins.parallel` and `builtins.wasm` exist only on Determinate; `convertHash`, `fetchClosure` and `outputOf` are not on Lix (`nix-impl-lix`, `nix-impl-determinate`).
- Lix's deprecated-features turn CRLF files, `.5` floats and URL literals into parse errors (`nix-impl-lix`).

finix-class projects (a different init and module system) ARE the breaking change; nothing there is one line.

## The real choices (active, ships something you can run)

| project | kind | deciding fact | source |
|---|---|---|---|
| CppNix | upstream | default; nix-command and flakes still experimental (RFC 136 plan) | `nix-impl-cppnix`, TESTED |
| Lix | fork of 2.18 | community governance, deprecated-features, no CA/dynamic/impure drvs | `nix-impl-lix`, TESTED |
| Determinate | downstream | flakes stable, lazy trees + parallel eval (binary defaults OFF), closed nixd, telemetry on | `nix-impl-determinate`, TESTED |
| Nix Super | fork | flakes/nix-command hard-on (TESTED: works with experimental-features ""), `nix system`/`nix home`, stale since 2026-05 | `nix-alt-nix-super` |
| nix-dram | 4 patches on nixpkgs' latest nix | default flake for bare installables, CI-built, lowest-risk fork; bare installables break on stock nix | `nix-alt-nix-dram` |
| Manix | downstream of master 2.37pre | unreleased libstore work, hard-enables ca/dynamic drvs; HEAD 5cc4538 FAILS its own `gc-transient` test (TESTED build) | `nix-alt-manix-manic-systems` |
| Snix | reimpl (store-first) | castore/nar-bridge in production; no fetchGit/flakes, daemon builds unimplemented | `nix-alt-snix` |
| Tvix | evaluator only now | store code moved to Snix 2025-05-27; barely maintained | `nix-alt-tvix` |
| nova-nix | reimpl | 100% drvPath parity on evaluable nixpkgs in CI vs 2.36.0, ~2.6x slower, own store db | `nix-alt-nova-nix` |
| iets | eval client | CI drvPath parity on all of nixpkgs vs nix-eval-jobs, 2-6x faster; in nixpkgs master since 2026-12-03, so absent from older pins | `nix-alt-iets` |
| fix | reimpl | whole-nixpkgs parity ran once in CI, but main CI red since 2026-10 | `nix-alt-fix` |
| GNU Guix | sibling, not an impl | shares drv format and daemon heritage; /gnu/store, own protocol, no cache/key interop | `nix-alt-gnu-guix-guix-daemon-fork-guix-system` |

Everything else in the reimplementation space (brix, jix, jinx x2, mlir-nix, noxios, hnix, nix-truffle, elnix, nixpkgs-rust, tsnix, ZIX) is single-author, mostly AI-written, with compatibility claims that are self-reported or measured only on the project author's own machine. Read the deep dive before trusting a number.

## System layers and NixOS-alikes

| project | deciding fact | source |
|---|---|---|
| nix-darwin | reimplements NixOS option names for macOS; aborts if Determinate is installed unless `nix.enable = false` | `nix-alt-nix-darwin` |
| system-manager | imports real NixOS modules onto Ubuntu/Debian hosts' systemd; branch must match nixpkgs release | `nix-alt-system-manager` |
| NixithOS | only one that keeps a NixOS config: compiles `systemd.services` to s6/dinit/runit/OpenRC/Finit; 7 weeks old, one dev | `nix-alt-nixithos` |
| vpsAdminOS | real runit/ZFS container-host OS (vpsFree.cz), 57 NixOS modules rewritten | `nix-alt-vpsadminos` |
| NixBSD | FreeBSD kernel + rc; FreeBSD support is in upstream Nix 2.35 | `nix-alt-nixbsd` |
| finix, sixos, NixNG, SLAM | **discovery-report depth only**, no deep dive was written | `nix-alt-finix`, `nix-alt-sixos`, `nix-alt-nixng`, `nix-alt-slam-system-layer-abstraction-modules` |
| others | Asterinas NixOS (Rust kernel, not production), nix-redox, Vix (Void+runit), dinix, Darnix (boot stub), not-os (boot test dead since 2022), nix-on-droid (last release 24.05) | their `nix-alt-*` cairns |

## Stores and caches

harmonia is the pick for serving your own store (nixpkgs ships `services.harmonia`); nix-serve-ng serves uncompressed, single key, and is drifting onto Lix; Styx needs an EROFS fscache backend Linux removed in 7.2; nix-grpc-store is CppNix 2.31+ only. Sources: `nix-alt-harmonia`, `nix-alt-nix-serve-ng`, `nix-alt-styx-dnr`, `nix-alt-nix-grpc-store`.

## nixpkgs forks

Cyberus Linux (paid 5-year 26.05 LTS), nuschtpkgs (upstream + backports, no cache), rstats-on-nix (dated R snapshots for {rix}), loongson (LoongArch port, own cache, key rotated 2026-11-10), fp (one author, removes aliases). Determinate Secure Packages is the commercial one. See their `nix-alt-*` cairns.

## What is NOT verified

- The 131 projects plus appendices come from one discovery pass; lobste.rs was unreachable and Codeberg search refused, so the list can miss projects.
- Only the rows marked TESTED were run. Deep-dive findings are research reports with URLs; their numbers were not reproduced.
- The four NixOS-alikes above (finix, sixos, NixNG, SLAM) have no deep dive.

## Related cairns

- [[nix-reference]]
- [[nix-impl-cppnix]]
- [[nix-impl-lix]]
- [[nix-impl-determinate]]
- [[nix-pipe-operators]]
- [[nix-alt-nix-super]]
- [[nix-alt-nix-dram]]
- [[nix-alt-manix-manic-systems]]
- [[nix-alt-snix]]
- [[nix-alt-tvix]]
- [[nix-alt-finix]]
- [[nix-alt-nix-darwin]]
- [[nix-alt-system-manager]]
- [[nix-alt-harmonia]]
- [[nix-alt-gnu-guix-guix-daemon-fork-guix-system]]
