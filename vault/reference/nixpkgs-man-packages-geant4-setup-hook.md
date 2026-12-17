---
source: cairns/nixpkgs-man-packages-geant4-setup-hook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-geant4-setup-hook

> nixpkgs manual, packages/geant4.section.md: Setup hook -- The setup hook included in the package applies the environment variables set by the `geant4.sh` script, which is typically necessary for compiling `make`-bas...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/geant4.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#geant4-hook

## Setup hook {#geant4-hook}

The setup hook included in the package applies the environment variables set by the [`geant4.sh` script](https://github.com/Geant4/geant4/blob/master/cmake/Modules/G4ConfigureGNUMakeHelpers.cmake#L4-L55), which is typically necessary for compiling `make`-based programs that depend on Geant4.

## Related cairns

- [[nix-reference]]
