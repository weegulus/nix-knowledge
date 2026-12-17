+++
name = "nix-pkgs-ghc-standalone-archive"
description = "pkgs.ghc-standalone-archive -- ghc-standalone-archive pkgs.ghc-standalone-archive Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-ghc-standalone-archive"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.ghc-standalone-archive

source: https://noogle.dev/f/pkgs/ghc-standalone-archive/ (fetched 2026-12-08T04:03:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

### ghc-standalone-archive

## pkgs.ghc-standalone-archive

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
{
      haskellPackages,
      src,
      deps ? p: [ ],
      name,
    }:
    let
      inherit (haskellPackages) ghc ghcWithPackages;
      with-env = ghcWithPackages deps;
      ghcName = "${ghc.targetPrefix}ghc";
    in
    runCommand name
      {
        buildInputs = [
          with-env
          cctools
        ];
      }
      ''
        mkdir -p $out/lib
        mkdir -p $out/include
        ${ghcName} ${src} -staticlib -outputdir . -o $out/lib/${name}.a -stubdir $out/include
        for file in ${ghc}/lib/${ghcName}-${ghc.version}/include/*; do
          ln -sv $file $out/include
        done
      ''

```
