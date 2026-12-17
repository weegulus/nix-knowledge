+++
name = "nix-pkgs-rustpackages-buildrustpackages-rustplatform-buildrustpackage-constructdrv"
description = "pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.constructDrv -- This function creates a derivation, and returns it in the form of a package attribute set that refers to the derivation's outputs."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-rustpackages-buildrustpackages-rustplatform-buildrustpackage-constructdrv", "pkgs-beampackages-beampackages-buildmix-constructdrv", "pkgs-beampackages-beampackages-buildrebar3-constructdrv", "pkgs-beampackages-beampackages-mixrelease-constructdrv", "pkgs-beampackages-buildmix-constructdrv", "pkgs-beampackages-buildrebar3-constructdrv", "pkgs-beampackages-mixrelease-constructdrv", "pkgs-rustpackages-rustplatform-buildrustpackage-constructdrv", "pkgs-stdenv-mkderivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.constructDrv

source: https://noogle.dev/f/pkgs/rustPackages/buildRustPackages/rustPlatform/buildRustPackage/constructDrv/ (fetched 2026-12-08T04:08:45Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.beamPackages.beamPackages.buildMix.constructDrv`, `pkgs.beamPackages.beamPackages.buildRebar3.constructDrv`, `pkgs.beamPackages.beamPackages.mixRelease.constructDrv`, `pkgs.beamPackages.buildMix.constructDrv`, `pkgs.beamPackages.buildRebar3.constructDrv`, `pkgs.beamPackages.mixRelease.constructDrv`, `pkgs.rustPackages.rustPlatform.buildRustPackage.constructDrv`, `pkgs.stdenv.mkDerivation`

### constructDrv

## pkgs.rustPackages.buildRustPackages.rustPlatform.buildRustPackage.constructDrv

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

This function creates a derivation, and returns it in the form of a package attribute set that refers to the derivation's outputs.

`mkDerivation` takes many argument attributes, most of which affect the derivation environment, but `meta` and `passthru` only directly affect package attributes.

The `mkDerivation` argument attributes can be made to refer to one another by passing a function to `mkDerivation`. See Fixed-point argument of `mkDerivation`.

Reference documentation see: https://nixos.org/manual/nixpkgs/stable/#sec-using-stdenv

This is used as the fundamental building block of most other functions in Nixpkgs for creating derivations.

Most arguments are also passed through to the underlying call of `derivation`.

##### Noogle detected

### Aliases

- pkgs.beamPackages.buildMix.constructDrv
- pkgs.beamPackages.buildRebar3.constructDrv
- pkgs.beamPackages.mixRelease.constructDrv
- pkgs.beamPackages.beamPackages.buildMix.constructDrv
- pkgs.beamPackages.beamPackages.buildRebar3.constructDrv
- pkgs.beamPackages.beamPackages.mixRelease.constructDrv
- pkgs.rustPackages.rustPlatform.buildRustPackage.constructDrv
- pkgs.stdenv.mkDerivation

### Implementation

The following is the current implementation of this function.

```
mkDerivation = fnOrAttrs: makeDerivationExtensible (toFunction fnOrAttrs);

```
