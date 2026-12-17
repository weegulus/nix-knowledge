+++
name = "nix-pkgs-releasetools-aggregate"
description = "pkgs.releaseTools.aggregate -- aggregate pkgs.releaseTools.aggregate Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-aggregate"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.aggregate

source: https://noogle.dev/f/pkgs/releaseTools/aggregate/ (fetched 2026-12-08T04:08:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

### aggregate

## pkgs.releaseTools.aggregate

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
      name,
      constituents,
      meta ? { },
    }:
    pkgs.runCommand name
      {
        inherit constituents meta;
        preferLocalBuild = true;
        _hydraAggregate = true;
      }
      ''
        mkdir -p $out/nix-support
        touch $out/nix-support/hydra-build-products
        echo $constituents > $out/nix-support/hydra-aggregate-constituents

        # Propagate build failures.
        for i in $constituents; do
          if [ -e $i/nix-support/failed ]; then
            touch $out/nix-support/failed
          fi
        done
      ''

```
