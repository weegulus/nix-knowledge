+++
name = "nix-pkgs-agdapackages-mklibraryfile"
description = "pkgs.agdaPackages.mkLibraryFile -- mkLibraryFile pkgs.agdaPackages.mkLibraryFile Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-agdapackages-mklibraryfile"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.agdaPackages.mkLibraryFile

source: https://noogle.dev/f/pkgs/agdaPackages/mkLibraryFile/ (fetched 2026-12-08T03:55:34Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkLibraryFile

## pkgs.agdaPackages.mkLibraryFile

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
pkgs:
    let
      pkgs' = if isList pkgs then pkgs else pkgs self;
    in
    writeText "libraries" (concatMapStrings (p: "${p}/${p.libraryFile}\n") pkgs')

```
