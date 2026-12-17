+++
name = "nix-pkgs-haskell-lib-triggerrebuild"
description = "pkgs.haskell.lib.triggerRebuild -- Add a dummy command to trigger a build despite an equivalent earlier build that is present in the store or cache."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-triggerrebuild"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.triggerRebuild

source: https://noogle.dev/f/pkgs/haskell/lib/triggerRebuild/ (fetched 2026-12-08T04:05:39Z, noogle's nixpkgs master, not the pin this reference was generated from)

### triggerRebuild

## pkgs.haskell.lib.triggerRebuild

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Add a dummy command to trigger a build despite an equivalent earlier build that is present in the store or cache.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
triggerRebuild = drv: i: compose.triggerRebuild i drv;

```
