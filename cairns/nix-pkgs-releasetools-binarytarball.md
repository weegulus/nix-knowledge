+++
name = "nix-pkgs-releasetools-binarytarball"
description = "pkgs.releaseTools.binaryTarball -- compatibility Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-binarytarball"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.binaryTarball

source: https://noogle.dev/f/pkgs/releaseTools/binaryTarball/ (fetched 2026-12-08T04:08:03Z, noogle's nixpkgs master, not the pin this reference was generated from)

### binaryTarball

## pkgs.releaseTools.binaryTarball

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

compatibility

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
binaryTarball =
    args:
    import ./binary-tarball.nix (
      {
        inherit lib stdenv;
      }
      // args
    );

```
