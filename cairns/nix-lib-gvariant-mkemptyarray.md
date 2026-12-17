+++
name = "nix-lib-gvariant-mkemptyarray"
description = "lib.gvariant.mkEmptyArray -- Returns the GVariant array from the given empty Nix list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-gvariant-mkemptyarray"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.gvariant.mkEmptyArray

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/gvariant.nix:236` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/gvariant/mkEmptyArray/

Returns the GVariant array from the given empty Nix list.

# Inputs

`elemType`

: 1\. Function argument

# Type

```
mkEmptyArray :: GVariantType -> GVariant
```

# Examples
:::{.example}
## `lib.gvariant.mkEmptyArray` usage example

```nix
# Creating an empty string array
lib.gvariant.mkEmptyArray (lib.gvariant.type.string)
```

:::
