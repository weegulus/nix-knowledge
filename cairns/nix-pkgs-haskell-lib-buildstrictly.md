+++
name = "nix-pkgs-haskell-lib-buildstrictly"
description = "pkgs.haskell.lib.buildStrictly -- Build the package in a strict way to uncover potential problems."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-buildstrictly"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.buildStrictly

source: https://noogle.dev/f/pkgs/haskell/lib/buildStrictly/ (fetched 2026-12-08T04:04:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildStrictly

## pkgs.haskell.lib.buildStrictly

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Build the package in a strict way to uncover potential problems. This includes buildFromSdist and failOnAllWarnings.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
buildStrictly = pkg: buildFromSdist (failOnAllWarnings pkg);

```
