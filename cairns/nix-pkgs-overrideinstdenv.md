+++
name = "nix-pkgs-overrideinstdenv"
description = "pkgs.overrideInStdenv -- for other dependencies."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-overrideinstdenv"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.overrideInStdenv

source: https://noogle.dev/f/pkgs/overrideInStdenv/ (fetched 2026-12-08T04:07:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrideInStdenv

## pkgs.overrideInStdenv

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

for other dependencies.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
overrideInStdenv =
    stdenv: pkgs:
    stdenv.override (prev: {
      allowedRequisites = null;
      extraBuildInputs = (prev.extraBuildInputs or [ ]) ++ pkgs;
    });

```
