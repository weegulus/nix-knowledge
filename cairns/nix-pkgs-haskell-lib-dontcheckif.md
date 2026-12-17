+++
name = "nix-pkgs-haskell-lib-dontcheckif"
description = "pkgs.haskell.lib.dontCheckIf -- The dontCheckIf variant sets doCheck = false if the condition applies."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-dontcheckif"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.dontCheckIf

source: https://noogle.dev/f/pkgs/haskell/lib/dontCheckIf/ (fetched 2026-12-08T04:04:51Z, noogle's nixpkgs master, not the pin this reference was generated from)

### dontCheckIf

## pkgs.haskell.lib.dontCheckIf

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

The dontCheckIf variant sets doCheck = false if the condition applies. In any other case the previously set/default value is used. This prevents accidentally re-enabling tests in a later override.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
dontCheckIf = drv: condition: compose.dontCheckIf condition drv;

```
