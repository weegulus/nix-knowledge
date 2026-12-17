+++
name = "nix-pkgs-haskell-lib-overridesrc"
description = "pkgs.haskell.lib.overrideSrc -- Override the sources for the package and optionally the version."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-overridesrc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.overrideSrc

source: https://noogle.dev/f/pkgs/haskell/lib/overrideSrc/ (fetched 2026-12-08T04:05:28Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrideSrc

## pkgs.haskell.lib.overrideSrc

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Override the sources for the package and optionally the version. This also takes of removing editedCabalFile.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
overrideSrc = drv: src: compose.overrideSrc src drv;

```
