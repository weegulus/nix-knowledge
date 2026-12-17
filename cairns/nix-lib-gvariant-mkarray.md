+++
name = "nix-lib-gvariant-mkarray"
description = "lib.gvariant.mkArray -- Returns the GVariant array from the given type of the elements and a Nix list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-gvariant-mkarray"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.gvariant.mkArray

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/gvariant.nix:192` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/gvariant/mkArray/

Returns the GVariant array from the given type of the elements and a Nix list.

# Inputs

`elems`

: 1\. Function argument

# Type

```
mkArray :: [Any] -> GVariant
```

# Examples
:::{.example}
## `lib.gvariant.mkArray` usage example

```nix
# Creating a string array
lib.gvariant.mkArray [ "a" "b" "c" ]
```

:::
