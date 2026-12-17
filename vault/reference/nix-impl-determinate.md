---
source: cairns/nix-impl-determinate.md
tags: [nix, determinate, detsys, determinate-nix, flakehub, lazy-trees, parallel-eval, implementation, nix-implementations]
type: reference
status: migrated
verified: 2026-12-07
---

# nix-impl-determinate

> Determinate Nix (Determinate Systems' CppNix downstream, v3.x tracking upstream 2.35.6): flakes and nix-command stable, 7 extra xp features (parallel-eval, wasm-builtin, provenance, baked-derivations...), lazy-trees/eval-cores settings that default off in the binary despite docs saying on, extra commands, the closed determinate-nixd daemon, telemetry, FlakeHub, and how it lands on NixOS. Built from main 59ec5e4 and dumped 2026-12-07.

Verified 2026-12-07: `github:DeterminateSystems/nix-src` main 59ec5e4 was built (the binary reports 3.24.5 on 2.35.6) and dumped; every delta and default below is from that dump compared with upstream nix 2.35.6. The install.determinate.systems narinfo for the 3.24.5 store path was fetched (200, signed `cache.flakehub.com-3`/`-4`); `cache.flakehub.com`'s `nix-cache-info` returned 401. The company, telemetry, FlakeHub, nixd and NixOS module details come from secondary research with a URL per claim and were NOT independently regrounded.

## What it is

Determinate Systems' downstream build of CppNix. GitHub fork of NixOS/nix, LGPL-2.1. Versions are 3.x and each tracks an upstream release: `nix --version` on the build is `nix (Determinate Nix 3.24.5) 2.35.6`, while upstream was already at 2.36.0. Co-founded by Eelco Dolstra (who wrote Nix) and Graham Christensen. "Determinate Nix" is officially two parts: the patched CLI/daemon (`nix-src`, LGPL) and **determinate-nixd**, which ships binary-only; no source repo (`gh api` 404) and no license text found.

## Exact delta vs upstream 2.35.6 (from the dumps)

| surface | only in Determinate | only in upstream |
|---|---|---|
| xp features | `baked-derivations`, `build-time-fetch-tree`, `cnsa`, `parallel-eval`, `provenance`, `wasm-builtin`, `wasm-derivations` | `flakes`, `nix-command` (stable in Determinate, so no longer xp) |
| builtins (all xp on) | `bakedDerivation`, `derivationWithMeta`, `filterAttrs`, `parallel`, `wasm` | none |
| commands | `flake bake`, `key convert-{public,secret}-to-pem`, `nario {export,import,list}`, `provenance {show,verify}`, `ps`, `serve`, `top` | none |
| settings | `build-provenance-tags`, `eval-cores`, `eval-max-fibers`, `host-name`, `lazy-locks`, `lazy-trees`, `nix-219-compat`, `otlp`, `otlp-compression`, `otlp-endpoint`, `otlp-headers`, `session-id` | none |
| changed defaults | `flake-registry` = `https://install.determinate.systems/flake-registry/stable/flake-registry.json`; `upgrade-nix-store-path-url` = `""` | |

`parallel` and `wasm` exist in `builtins` once `parallel-eval` / `wasm-builtin` are on, but they are NOT in `nix __dump-language`. `filterAttrs` is a builtin here and NOT upstream, so code written for Determinate that calls `builtins.filterAttrs` breaks on CppNix and Lix; `lib.filterAttrs` works everywhere.

## The lazy-trees / parallel-eval contradiction (TESTED in the binary)

The built binary's defaults are `lazy-trees = false`, `lazy-locks = false`, `eval-cores = 1`. The docs say lazy trees and parallel evaluation are "enabled by default for all users". So whatever turns them on is outside the binary: determinate-nixd, its config, or the feature-flag check-in. **Which one is UNKNOWN.** On NixOS you would set them yourself: `nix.settings.lazy-trees = true; nix.settings.eval-cores = 0;`. The binary's own docs say `0` means all cores, it covers `nix search`, `flake check`, `flake show`, `eval --json` and `builtins.parallel`, and `--debugger` turns multi-threaded eval back off.

Lazy trees are why upstream refused the feature: NixOS/nix#13225 "Lazy trees v2" closed unmerged 2026-07-16 over non-determinism, "exposing entropy in the language". `lazy-locks = true` writes locks "not backward compatible with older versions of Nix" (from `eval-settings.hh`).

## On NixOS (from the determinate flake's modules/nixos.nix -- NOT tested)

- input `https://flakehub.com/f/DeterminateSystems/determinate/3`, module `determinate.nixosModules.default`.
- `determinate.enable` defaults to **true**. It sets `nix.package`, moves `nix.settings` into `/etc/nix/nix.custom.conf`, swaps the nix-daemon `ExecStart` for `determinate-nixd ... daemon`, and pins the `nixpkgs` registry entry to `DeterminateSystems/nixpkgs-weekly/0.1` unless you set `nix.registry.nixpkgs.flake`.
- first switch needs the cache or it builds from source: substituter `https://install.determinate.systems`, key `cache.flakehub.com-3:hJuILl5sVK4iKm86JzgdXW12Y2Hwd5G07qKtHTOcDCM=`. TESTED: that cache serves the 3.24.5 narinfo with no auth (200), signed `cache.flakehub.com-3` and `-4`; `cache.flakehub.com` itself is 401.
- switching back is undocumented; `determinate.enable = false` reverts it per the module source (ASSUMED).
- no nixpkgs attribute; building `github:DeterminateSystems/nix-src#nix-cli` from source was 36 derivations including a wasmtime compile.

## Telemetry (from secondary research)

Crash reports (Sentry) and a feature-flag/telemetry client are **on by default**. Opt out with `DETSYS_IDS_TELEMETRY=disabled`, `NIX_SENTRY_ENDPOINT=""`, or `telemetry.sentry.endpoint: null` in `/etc/determinate/config.json`. Their docs warn that turning telemetry off also turns off feature rollout.

## When to pick it

Reasons to choose it: flakes treated as stable with a vendor behind them, parallel eval, lazy trees, provenance, FlakeHub (private flakes and FlakeHub Cache are paid), or the macOS extras (Keychain certs, native Linux builder). The costs are a single-vendor fork, a closed daemon, default-on telemetry, and code that can quietly come to depend on Determinate-only builtins and settings.

## Related cairns

- [[nix-reference]]
- [[nix-implementations]]
- [[nix-impl-cppnix]]
- [[nix-impl-lix]]
- [[nix-setting-lazy-trees]]
- [[nix-setting-eval-cores]]
- [[nix-builtin-wasm]]
- [[fzakaria-nix-eval-traps]]
