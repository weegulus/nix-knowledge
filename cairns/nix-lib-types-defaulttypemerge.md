+++
name = "nix-lib-types-defaulttypemerge"
description = "lib.types.defaultTypeMerge -- takes two type functors and return the merged type Noogle detected Aliases - lib.defaultTypeMerge Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-defaulttypemerge", "lib-defaulttypemerge"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.defaultTypeMerge

source: https://noogle.dev/f/lib/types/defaultTypeMerge/ (fetched 2026-12-08T03:54:11Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.defaultTypeMerge`

### defaultTypeMerge

## lib.types.defaultTypeMerge

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

takes two type functors and return the merged type

##### Noogle detected

### Aliases

- lib.defaultTypeMerge

### Implementation

The following is the current implementation of this function.

```
defaultTypeMerge =
    f: f':
    let
      mergedPayload = f.binOp f.payload f'.payload;

      hasPayload =
        assert (f'.payload != null) == (f.payload != null);
        f.payload != null;
    in
    # Abort early: cannot merge different types
    if f.name != f'.name then
      null
    else

    if hasPayload then
      if mergedPayload == null then null else f.type mergedPayload
    else
      f.type;

```
