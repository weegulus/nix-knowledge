+++
name = "nix-pkgs-rustpackages-buildrustpackages-rustplatform-packages"
description = "pkgs.rustPackages.buildRustPackages.rustPlatform.packages -- packages pkgs.rustPackages.buildRustPackages.rustPlatform.packages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-rustpackages-buildrustpackages-rustplatform-packages", "pkgs-rustpackages-rustplatform-packages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.rustPackages.buildRustPackages.rustPlatform.packages

source: https://noogle.dev/f/pkgs/rustPackages/buildRustPackages/rustPlatform/packages/ (fetched 2026-12-08T04:09:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.rustPackages.rustPlatform.packages`

### packages

## pkgs.rustPackages.buildRustPackages.rustPlatform.packages

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.rustPackages.rustPlatform.packages

### Implementation

The following is the current implementation of this function.

```
self:
    let
      inherit (self) callPackage;
    in
    {
      fetchCargoVendor = buildPackages.callPackage ../../../build-support/rust/fetch-cargo-vendor.nix {
        inherit cargo;
      };

      buildRustPackage = callPackage ../../../build-support/rust/build-rust-package {
        inherit
          stdenv
          rustc
          cargo
          cargo-auditable
          ;
      };

      importCargoLock = buildPackages.callPackage ../../../build-support/rust/import-cargo-lock.nix {
        inherit cargo;
      };

      rustcSrc = callPackage ./rust-src.nix {
        inherit runCommand rustc;
      };

      rustLibSrc = callPackage ./rust-lib-src.nix {
        inherit runCommand rustc;
      };

      # Useful when rebuilding std
      # e.g. when building wasm with wasm-pack
      rustVendorSrc = callPackage ./rust-vendor-src.nix {
        inherit runCommand rustc;
      };

      # Useful when rebuilding std
      # e.g. when building wasm with wasm-pack
      # Only contains crates needed to rebuild std, much smaller than rustVendorSrc
      rustLibVendorSrc = callPackage ./rust-lib-vendor-src.nix {
        inherit symlinkJoin;
        inherit (self) rustLibSrc;
      };

      # Hooks
      inherit
        (callPackages ../../../build-support/rust/hooks {
          inherit
            stdenv
            ;
        })
        cargoBuildHook
        cargoCheckHook
        cargoInstallHook
        cargoNextestHook
        cargoSetupHook
        maturinBuildHook
        bindgenHook
        ;

      # Let packages reference the build derivations, e.g. for disallowedReferences.
      # Get rid of the splicing though, so `nativeBuildInputs = [ rustPlatform.rust.rustc ]` works.
      rust = {
        rustc = rustc.__spliced.hostTarget or rustc;
        cargo = cargo.__spliced.hostTarget or cargo;
      };
    }

```
