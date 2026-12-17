+++
name = "nix-lib-gvariant-mkvariant"
description = "lib.gvariant.mkVariant -- Returns the GVariant variant from the given Nix value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-gvariant-mkvariant"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.gvariant.mkVariant

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/gvariant.nix:272` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/gvariant/mkVariant/

Returns the GVariant variant from the given Nix value. Variants are containers
of different GVariant type.

# Inputs

`elem`

: 1\. Function argument

# Type

```
mkVariant :: Any -> GVariant
```

# Examples
:::{.example}
## `lib.gvariant.mkVariant` usage example

```nix
lib.gvariant.mkArray [
  (lib.gvariant.mkVariant "a string")
  (lib.gvariant.mkVariant (lib.gvariant.mkInt32 1))
]
```

:::
