---
source: cairns/nix-impl-lix.md
tags: [nix, lix, fork, implementation, cppnix, nix-implementations]
type: reference
status: migrated
verified: 2026-12-07
---

# nix-impl-lix

> Lix, the community fork of CppNix (from 2.18, versions 2.90+): what it drops, what it adds, the exact feature delta against nix 2.36 from binary dumps, how to switch to it on NixOS, and the traps. Dumped from lix 2.95.4 and 2.96.0 binaries on 2026-12-07.

Measurement basis: the deltas below were computed on 2026-12-07 from `__dump-language`, `__dump-cli`, `__dump-xp-features` and `config show` of nix 2.36.0 against lix 2.96.0. `builtins.nixVersion` and `builtins.langVersion` were evaluated on lix 2.95.4, the `lixPackageSets` attributes were evaluated on the nixpkgs revision used for the dumps, and the pipe behaviour was tested (see `nix-pipe-operators`). Governance, history and switching guidance come from the Lix project's own pages as read by a research pass, with a URL per claim, and were NOT independently re-checked except where marked TESTED.

## What it is

A fork of CppNix. The last shared release is 2.18 (lix.systems/about). TESTED: `builtins.nixVersion` on lix 2.95.4 returns `"2.18.3-lix"` forever, and `builtins.langVersion` is `6`, the same as nix 2.35.6. **Feature-detect with `builtins ? name`, never with `nixVersion`.** Versions start at 2.90 (2024-07-10). 2.96.0 is the newest release (2026-10-13) and `main` is 2.97-pre.

Run by a community core team, hosted by AFNix (a French non-profit), with NLnet grant money. The stated reason for existing is an alternative to "the commercial interests that have long plagued both upstream CppNix and corporate-authored forks", plus regressions upstream (lix.systems/about).

## Exact delta vs nix 2.36.0 (from the dumps, not from docs)

| surface | only in nix 2.36.0 | only in lix 2.96.0 |
|---|---|---|
| builtins (all xp on) | `convertHash`, `fetchClosure`, `outputOf` | none |
| xp features | `blake3-hashes`, `ca-derivations`, `configurable-impure-env`, `dynamic-derivations`, `external-builders`, `fetch-closure`, `fetch-tree`, `git-hashing`, `impure-derivations`, `local-overlay-store`, `mounted-ssh-store`, `parse-toml-timestamps`, `pipe-operators`, `recursive-nix`, `verified-fetches` | `coerce-integers`, `flake-self-attrs`, `lix-custom-sub-commands`, `pipe-operator`, `repl-automation`, `rpc-sockets` |
| commands | `config check`, `env`, `env shell`, `flake prefetch-inputs`, `formatter {build,run}`, `hash convert`, `nar pack`, `profile add`, `registry resolve`, `store add`, `store build-trace ...`, `store info`, `store roots-daemon`, `store submit-output`, `version` | `doctor`, `profile install`, `shell`, `store ping` (real commands; nix 2.36 keeps them only as aliases) |
| settings | `allow-dirty-locks`, `allow-new-privileges`, `build-hook-kill-timeout`, `commit-lock-file-summary`, `connect-timeout`, `download-buffer-size`, `eval-attrset-update-layer-rhs-threshold`, `eval-profile-file`, `eval-profiler`, `eval-profiler-frequency`, `external-builders`, `filetransfer-retry-*` (5), `filter-syscalls`, `fsync-store-paths`, `impure-env`, `json-log-path`, `lint-{absolute,short}-path-literals`, `lint-url-literals`, `narinfo-cache-meta-ttl`, `nix-shell-always-looks-for-shell-nix`, `nix-shell-shebang-arguments-relative-to-script`, `trace-import-from-derivation`, `trust-tarballs-from-git-forges`, `upgrade-nix-store-path-url`, `warn-large-path-threshold`, `warn-short-path-literals` | `builtin-builder-sandbox-paths`, `commit-lockfile-summary`, `deprecated-features`, `download-attempts`, `enable-core-dumps`, `extra-local-jobs`, `initial-connect-timeout`, `log-format`, `max-connect-timeout`, `pasta-path`, `repl-overlays`, `temp-dir`, `warn-import-from-derivation` |

Note the spelling traps in that table: `pipe-operators`/`pipe-operator`, `commit-lock-file-summary`/`commit-lockfile-summary`. The research pass guessed `preallocate-contents` was Lix-only; both dumps have it.

Lix 2.95.4 -> 2.96.0 (dumps): xp `rpc-sockets` added, `daemon-trust-override` removed, `nix realisation` removed.

## Lix-only mechanism: deprecated features

Old syntax goes warn -> off by default -> error. Re-allow per feature with `extra-deprecated-features = <name>`. There are 15 in 2.96 (`nix __dump-dp-features`): `url-literals`, `ancient-let`, `rec-set-overrides`, `cr-line-endings`, `nul-bytes`, `shadow-internal-symbols`, `tokens-no-whitespace`, `floating-without-zero`, `broken-string-escape`, `broken-string-indentation`, `or-as-identifier`, `rec-set-dynamic-attrs`, `rec-set-merges`, `nix-path-shadow`, `floor-ceil-corrupt-integers`. Each has a `nix-dp-*` cairn. CppNix has none of this; it has `lint-*-literals` settings instead. **Code that parses on CppNix can be a hard parse error on Lix** (CRLF files, `.5`, `0a`, URL literals).

## Switching on NixOS (attributes TESTED on the dump's nixpkgs revision)

```nix
nix.package = pkgs.lixPackageSets.stable.lix;   # 2.95.4 on that revision
nix.package = pkgs.lixPackageSets.lix_2_96.lix; # newest release, 2.96.0, cached
```

On that revision `stable` and `latest` are both 2.95.4, `lix_2_96` is 2.96.0, and `git` is `2.97.0-pre-20261014`. `lix_2_93` and `lix_2_94` THROW (removed), even though lix.systems' own example still names `lix_2_93`. The research pass reports that the lix.systems "advanced" path also overlays `nixpkgs-review`, `nix-eval-jobs`, `nix-fast-build` and `colmena` from `lixPackageSets.stable`, and that the `lix-project/nixos-module` is now only for running Lix `main`.

Switching back means dropping the `nix.package` line (ASSUMED; no Lix doc says so). The research pass found one one-way state change: a profile manifest rewritten by Lix 2.90+ cannot be read by older Lix.

## Traps

- Pipes: list both `pipe-operators` and `pipe-operator`, see `nix-pipe-operators`. Mixing `|>` and `<|` parses on Lix and is a syntax error on CppNix.
- `fetchTree` is gated by `flakes` on Lix and by `fetch-tree` on CppNix (see `nix-builtin-fetchtree`).
- No lazy trees, no libgit2, and flakes are "frozen in their current feature set". Since 2.96, a `flake.nix` using `let` or interpolation in inputs does not evaluate on CppNix.
- devenv, nixd, attic-client, nix-init and nurl are pinned back to CppNix by the lix-project overlay.
- The daemon protocol floor is CppNix 2.18. Whether a CppNix client newer than 2.18 talks to a Lix daemon is UNKNOWN.

## When to pick it

A community-governed Nix with a deprecation path for language foot-guns and better REPL and debugger errors, for setups that do not use CA, dynamic or impure derivations, `fetchClosure`, or the newer CppNix commands. What is given up: CppNix-only xp features and anything Determinate-only (lazy trees, parallel eval).

## Related cairns

- [[nix-reference]]
- [[nix-implementations]]
- [[nix-impl-cppnix]]
- [[nix-impl-determinate]]
- [[nix-pipe-operators]]
- [[nix-dp-url-literals]]
