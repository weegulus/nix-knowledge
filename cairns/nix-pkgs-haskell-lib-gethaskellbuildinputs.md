+++
name = "nix-pkgs-haskell-lib-gethaskellbuildinputs"
description = "pkgs.haskell.lib.getHaskellBuildInputs -- package."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-gethaskellbuildinputs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.getHaskellBuildInputs

source: https://noogle.dev/f/pkgs/haskell/lib/getHaskellBuildInputs/ (fetched 2026-12-08T04:05:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

### getHaskellBuildInputs

## pkgs.haskell.lib.getHaskellBuildInputs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

package.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
getHaskellBuildInputs = p: (getBuildInputs p).haskellBuildInputs;

```
