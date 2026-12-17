---
source: cairns/nixpkgs-man-languages-frameworks-lean4-relationship-to-earlier-lean-4-nix-support.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lean4-relationship-to-earlier-lean-4-nix-support

> nixpkgs manual, languages-frameworks/lean4.section.md: Relationship to earlier Lean 4 Nix support -- Users familiar with the per-module derivation approach (2020–2025) should note that `buildLakePackage` follows a different architecture.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lean4.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lean4-history

## Relationship to earlier Lean 4 Nix support {#lean4-history}

Users familiar with the per-module derivation approach (2020–2025) should note that `buildLakePackage` follows a different architecture. The earlier integration discovered dependencies at evaluation time via import-from-derivation — an ambitious attempt to reconcile declarative package management with fine-grained build semantics, ultimately undermined by Nix's own evaluation model. It was [removed upstream](https://github.com/leanprover/lean4/commit/535435955b482176e8d62a54deebcacdec0827db). `buildLakePackage` treats Lake as a build driver and uses Nix for package-level boundaries, while `nix develop` and `nix-shell` achieve feature parity with the vanilla Lake development experience.

## Related cairns

- [[nix-reference]]
