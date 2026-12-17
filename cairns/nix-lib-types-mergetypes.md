+++
name = "nix-lib-types-mergetypes"
description = "lib.types.mergeTypes -- Merges two option types together."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-mergetypes"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.mergeTypes

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2750` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/mergeTypes/

Merges two option types together.

:::{.note}
Uses the type merge function of the first type, to merge it with the second type.

Usually types can only be merged if they are of the same type
:::

# Inputs

: `a` (option type): The first option type.
: `b` (option type): The second option type.

# Returns

- The merged option type.
- `{ _type = "merge-error"; error = "Cannot merge types"; }` if the types can't be merged.

# Examples
:::{.example}
## `lib.types.mergeTypes` usage example
```nix
let
  enumAB = lib.types.enum ["A" "B"];
  enumXY = lib.types.enum ["X" "Y"];
  # This operation could be notated as: [ A ] | [ B ] -> [ A B ]
  merged = lib.types.mergeTypes enumAB enumXY; # -> enum [ "A" "B" "X" "Y" ]
in
  assert merged.check "A"; # true
  assert merged.check "B"; # true
  assert merged.check "X"; # true
  assert merged.check "Y"; # true
  merged.check "C" # false
```
:::
