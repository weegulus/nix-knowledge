+++
name = "nix-pkgs-mkstdenvnolibs"
description = "pkgs.mkStdenvNoLibs -- mkStdenvNoLibs pkgs.mkStdenvNoLibs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-mkstdenvnolibs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.mkStdenvNoLibs

source: https://noogle.dev/f/pkgs/mkStdenvNoLibs/ (fetched 2026-12-08T04:06:52Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkStdenvNoLibs

## pkgs.mkStdenvNoLibs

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
stdenv:
    let
      bintools = stdenv.cc.bintools.override {
        libc = null;
        noLibc = true;
      };
    in
    stdenv.override {
      cc = stdenv.cc.override {
        libc = null;
        noLibc = true;
        extraPackages = [ ];
        inherit bintools;
      };
      allowedRequisites = lib.mapNullable (rs: rs ++ [ bintools ]) (stdenv.allowedRequisites or null);
    }

```
