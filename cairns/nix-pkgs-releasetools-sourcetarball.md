+++
name = "nix-pkgs-releasetools-sourcetarball"
description = "pkgs.releaseTools.sourceTarball -- sourceTarball pkgs.releaseTools.sourceTarball Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-releasetools-sourcetarball", "pkgs-releasetools-makesourcetarball"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.releaseTools.sourceTarball

source: https://noogle.dev/f/pkgs/releaseTools/sourceTarball/ (fetched 2026-12-08T04:08:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.releaseTools.makeSourceTarball`

### sourceTarball

## pkgs.releaseTools.sourceTarball

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.releaseTools.makeSourceTarball

### Implementation

The following is the current implementation of this function.

```
args:
    import ./source-tarball.nix (
      {
        inherit
          lib
          stdenv
          autoconf
          automake
          libtool
          ;
      }
      // args
    )

```
