---
source: cairns/nixpkgs-man-languages-frameworks-agda-building-agda-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-agda-building-agda-packages

> nixpkgs manual, languages-frameworks/agda.section.md: Building Agda packages -- The default build phase for `agdaPackages.mkDerivation` runs `agda --build-library`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/agda.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#building-agda-packages

### Building Agda packages {#building-agda-packages}

The default build phase for `agdaPackages.mkDerivation` runs `agda --build-library`.
If something else is needed to build the package (e.g. `make`) then the `buildPhase` should be overridden.
Additionally, a `preBuild` or `configurePhase` can be used if there are steps that need to be done prior to checking the library.
`agda` and the Agda libraries contained in `buildInputs` are made available during the build phase.

## Related cairns

- [[nix-reference]]
