+++
name = "nix-pkgs-haskell-lib-appendconfigureflag"
description = "pkgs.haskell.lib.appendConfigureFlag -- appendConfigureFlag adds a single argument that will be passed to the cabal configure command, after the arguments that have been defined in the initial declaration or previous overrides."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-appendconfigureflag"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.appendConfigureFlag

source: https://noogle.dev/f/pkgs/haskell/lib/appendConfigureFlag/ (fetched 2026-12-08T04:04:12Z, noogle's nixpkgs master, not the pin this reference was generated from)

### appendConfigureFlag

## pkgs.haskell.lib.appendConfigureFlag

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

appendConfigureFlag adds a single argument that will be passed to the cabal configure command, after the arguments that have been defined in the initial declaration or previous overrides.

Example:

```
> haskell.lib.appendConfigureFlag haskellPackages.servant "--profiling-detail=all-functions"

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
appendConfigureFlag = drv: x: compose.appendConfigureFlag x drv;

```
