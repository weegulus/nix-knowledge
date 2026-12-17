+++
name = "nix-lib-misc-mergeattrswithfunc"
description = "lib.misc.mergeAttrsWithFunc -- exists in both sets Noogle detected Aliases - lib.mergeAttrsWithFunc Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-mergeattrswithfunc", "lib-mergeattrswithfunc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.mergeAttrsWithFunc

source: https://noogle.dev/f/lib/misc/mergeAttrsWithFunc/ (fetched 2026-12-08T03:41:43Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeAttrsWithFunc`

### mergeAttrsWithFunc

## lib.misc.mergeAttrsWithFunc

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

exists in both sets

##### Noogle detected

### Aliases

- lib.mergeAttrsWithFunc

### Implementation

The following is the current implementation of this function.

```
mergeAttrsWithFunc =
    f: set1: set2:
    foldr (n: set: if set ? ${n} then setAttr set n (f set.${n} set2.${n}) else set) (set2 // set1) (
      attrNames set2
    );

```
