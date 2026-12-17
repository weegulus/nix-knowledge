+++
name = "nix-pkgs-overridecc"
description = "pkgs.overrideCC -- Override the compiler in stdenv for specific packages."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-overridecc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.overrideCC

source: https://noogle.dev/f/pkgs/overrideCC/ (fetched 2026-12-08T04:07:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrideCC

## pkgs.overrideCC

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Override the compiler in stdenv for specific packages.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
overrideCC =
    stdenv: cc:
    stdenv.override {
      allowedRequisites = null;
      cc = cc;
      hasCC = cc != null;
    };

```
