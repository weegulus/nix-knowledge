---
source: cairns/nixpkgs-man-languages-frameworks-lean4-development-shells.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lean4-development-shells

> nixpkgs manual, languages-frameworks/lean4.section.md: Development shells -- In `nix develop`, the scoped `lean4` and `buildLakePackage` provide the same toolchain used for hermetic builds.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lean4.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lean4-dev-shells

## Development shells {#lean4-dev-shells}

In `nix develop`, the scoped `lean4` and `buildLakePackage` provide the same toolchain used for hermetic builds. Note that Lake's normal dependency resolution is available in the shell — Lake may fetch dependencies not covered by `leanDeps` from the network, as is standard for Nix development shells.

## Related cairns

- [[nix-reference]]
