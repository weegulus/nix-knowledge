---
source: cairns/nix-impl-cppnix.md
tags: [nix, cppnix, upstream, implementation, nix-implementations, release, experimental-features]
type: reference
status: migrated
verified: 2026-12-07
---

# nix-impl-cppnix

> Upstream Nix (CppNix, NixOS/nix) as of 2026-12-07: 2.35.6 vs 2.36.0 deltas from dumps, nix-command and flakes still experimental with RFC 136 as the plan, the experimental-feature history, ~6-week releases, security advisories, and where CLI renames hide behind aliases.

Dumped 2026-12-07. The 2.35.6 vs 2.36.0 deltas and command aliases come from CLI/settings/builtins dumps and the alias tables in each source tree. Release history, RFCs, governance and advisories were gathered per claim via the GitHub API and regrounded only for the pipe-operators PR/RFC (see [[nix-pipe-operators]]). nixpkgs `nix` was plain 2.35.6 with no patches at the time.

## Package sets

`nixVersions` in nixpkgs carries `nix_2_10` up to `nix_2_36` plus `nixComponents_2_27` to `_2_36`.

## 2.35.6 -> 2.36.0 (dumps)

- settings: added `build-hook-kill-timeout`; removed `impersonate-linux-26`.
- xp: `daemon-trust-override` gone from the list (stabilised in 2.36, #16637/#16659).
- commands: added `nix store build-trace delete`, `nix store submit-output`, `nix version`; alias `nix store optimize` -> `optimise` (LinguisticVariation).
- builtins: no change.

## CLI renames hide behind aliases (source alias tables)

`__dump-cli` does not list aliases. They are in `src/nix/main.cc`, `store.cc` and `profile.cc`, each with a status: `nix shell` -> `nix env shell` (AcceptedShorthand); deprecated: `nix doctor` -> `config check`, `nix profile install` -> `profile add`, `nix store ping` -> `store info`, `nix realisation` -> `store build-trace`, `nix show-config` -> `config show`, `nix show-derivation` -> `derivation show`, plus the old flat names (`add-to-store`, `cat-nar`, `hash-file`, `to-base32`...). 26 in 2.35.6, 27 in 2.36.0. Flag aliases from source: `--offline`/`--no-net`, `--ignore-env`/`--ignore-environment`, `--keep-env-var`/`--keep`, `--unset-env-var`/`--unset`, `--skip-alive`/`--skip-live`.

## Stability (GitHub API)

- `nix-command` and `flakes` are still experimental on master; milestones #27 (flakes) and #28 (nix-command) are open. RFC 136 (merged 2023-08-13) is the plan: the CLI without flakes first, then flakes, whose final design needs another RFC. nix-command still takes breaking changes (`profile install` -> `add` in 2.30, `realisation` -> `store build-trace` in 2.35).
- stabilised or removed since 2.18: `discard-references` stable 2.18, `repl-flake` removed 2.22, `no-url-literals` -> `lint-url-literals` setting 2.34, `daemon-trust-override` stable 2.36, `parse-toml-timestamps` dropped on master after 2.36 (PR #16962, 2026-12-05, so 2.37).
- no deprecated-features mechanism like Lix's: deprecation is `lint-*` settings (`ignore`/`warn`/`fatal`), one-off warnings, and kept aliases.

## Releases

About every 6 weeks (RFC 106), with an `X.Y-maintenance` branch each. Supported: the latest release plus the one in the stable NixOS release. 2.36.0 is the newest (notes say 2026-11-16) and master reads 2.37.0.

Security: 17 advisories since 2024 were listed. The newest batch (2026-10-13, repair-flag store corruption, `genList` overflow, macOS seatbelt, installer ownership, LOCAL_PEERCRED) lists 2.35.3 among the patched versions, so 2.35.6 includes it (ASSUMED from the version ordering, not tested). GHSA-jm6c-h95p-6qhj (CA realisation poisoning via RegisterDrvOutput) lists no patched version.

## When to pick it

It is the default and what nixpkgs builds and tests against. The alternatives are Lix (deprecation discipline and community governance) and Determinate Nix (vendor support, lazy trees and parallel eval).

## Related cairns

- [[nix-reference]]
- [[nix-implementations]]
- [[nix-impl-lix]]
- [[nix-impl-determinate]]
- [[nix-pipe-operators]]
- [[nix-eval-profiler]]
- [[nix-conf-include]]
