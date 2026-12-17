+++
name = "nix-pkgs-addattrstoderivation"
description = "pkgs.addAttrsToDerivation -- Modify a stdenv so that the specified attributes are added to every derivation returned by its mkDerivation function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-addattrstoderivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.addAttrsToDerivation

source: https://noogle.dev/f/pkgs/addAttrsToDerivation/ (fetched 2026-12-08T03:55:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### addAttrsToDerivation

## pkgs.addAttrsToDerivation

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Modify a stdenv so that the specified attributes are added to every derivation returned by its mkDerivation function.

Example: stdenvNoOptimise = addAttrsToDerivation { env.NIX_CFLAGS_COMPILE = "-O0"; } stdenv;

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
addAttrsToDerivation = extraAttrs: overrideMkDerivationArgs (_: extraAttrs);

```
