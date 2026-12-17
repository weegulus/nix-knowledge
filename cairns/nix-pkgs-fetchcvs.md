+++
name = "nix-pkgs-fetchcvs"
description = "pkgs.fetchcvs -- fetchcvs pkgs.fetchcvs Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchcvs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchcvs

source: https://noogle.dev/f/pkgs/fetchcvs/ (fetched 2026-12-08T04:03:12Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchcvs

## pkgs.fetchcvs

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
      cvsRoot,
      module,
      tag ? null,
      date ? null,
      outputHash,
      outputHashAlgo,
    }:

    stdenvNoCC.mkDerivation {
      name = "cvs-export";
      builder = ./builder.sh;
      nativeBuildInputs = [
        cvs
        openssh
      ];

      strictDeps = true;
      __structuredAttrs = true;

      inherit outputHash outputHashAlgo;
      outputHashMode = "recursive";

      inherit
        cvsRoot
        module
        tag
        date
        ;
    }

```
