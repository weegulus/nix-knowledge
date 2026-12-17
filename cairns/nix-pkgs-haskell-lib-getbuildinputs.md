+++
name = "nix-pkgs-haskell-lib-getbuildinputs"
description = "pkgs.haskell.lib.getBuildInputs -- Get all of the build inputs of a haskell package, divided by category."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-getbuildinputs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.getBuildInputs

source: https://noogle.dev/f/pkgs/haskell/lib/getBuildInputs/ (fetched 2026-12-08T04:05:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

### getBuildInputs

## pkgs.haskell.lib.getBuildInputs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Get all of the build inputs of a haskell package, divided by category.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
getBuildInputs = p: p.getBuildInputs;

```
