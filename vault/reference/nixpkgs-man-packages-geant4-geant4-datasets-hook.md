---
source: cairns/nixpkgs-man-packages-geant4-geant4-datasets-hook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-geant4-geant4-datasets-hook

> nixpkgs manual, packages/geant4.section.md: Setup hook -- The hook provided by the packages in `geant4.data` will set an appropriate environment variable in the form of `G4[...]DATA`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/geant4.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#geant4-datasets-hook

### Setup hook {#geant4-datasets-hook}

The hook provided by the packages in `geant4.data` will set an appropriate environment variable in the form of `G4[...]DATA`. For example, for the `G4RadioactiveDecay` dataset, the `G4RADIOACTIVEDATA` environment variable is set to the value expected by Geant4.

## Related cairns

- [[nix-reference]]
