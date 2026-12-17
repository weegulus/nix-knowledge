+++
name = "nix-pkgs-haskell-lib-removeconfigureflag"
description = "pkgs.haskell.lib.removeConfigureFlag -- removeConfigureFlag drv x is a Haskell package like drv, but with all cabal configure arguments that are equal to x removed."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-removeconfigureflag"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.removeConfigureFlag

source: https://noogle.dev/f/pkgs/haskell/lib/removeConfigureFlag/ (fetched 2026-12-08T04:05:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### removeConfigureFlag

## pkgs.haskell.lib.removeConfigureFlag

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

removeConfigureFlag drv x is a Haskell package like drv, but with all cabal configure arguments that are equal to x removed.

```
> haskell.lib.removeConfigureFlag haskellPackages.servant "--verbose"

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
removeConfigureFlag = drv: x: compose.removeConfigureFlag x drv;

```
