+++
name = "nix-lib-attrsets-genattrs"
description = "lib.attrsets.genAttrs -- Generate an attribute set by mapping a function over a list of attribute names."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-genattrs", "lib-genattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.genAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1338` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.genAttrs`

noogle: https://noogle.dev/f/lib/attrsets/genAttrs/

Generate an attribute set by mapping a function over a list of
attribute names.

# Inputs

`names`

: Names of values in the resulting attribute set.

`f`

: A function, given the name of the attribute, returns the attribute's value.

# Type

```
genAttrs :: [String] -> (String -> a) -> { [String] :: a }
```

# Examples
:::{.example}
## `lib.attrsets.genAttrs` usage example

```nix
genAttrs [ "foo" "bar" ] (name: "x_" + name)
=> { foo = "x_foo"; bar = "x_bar"; }
```

:::
