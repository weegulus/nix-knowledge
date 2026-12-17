+++
name = "nix-lib-attrsets-zipattrs"
description = "lib.attrsets.zipAttrs -- Merge sets of attributes and combine each attribute value in to a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-zipattrs", "lib-zipattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.zipAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1571` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.zipAttrs`

noogle: https://noogle.dev/f/lib/attrsets/zipAttrs/

Merge sets of attributes and combine each attribute value in to a list.

Like `lib.attrsets.zipAttrsWith` with `(name: values: values)` as the function.

# Type

```
zipAttrs :: [{ [String] :: a }] -> { [String] :: [a] }
```

# Examples
:::{.example}
## `lib.attrsets.zipAttrs` usage example

```nix
zipAttrs [{a = "x";} {a = "y"; b = "z";}]
=> { a = ["x" "y"]; b = ["z"]; }
```

:::
