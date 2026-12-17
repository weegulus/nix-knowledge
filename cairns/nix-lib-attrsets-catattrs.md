+++
name = "nix-lib-attrsets-catattrs"
description = "lib.attrsets.catAttrs -- Collect each attribute named `attr` from a list of attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-catattrs", "builtins-catattrs", "lib-catattrs"]
related = ["nix-reference", "nix-builtin-catattrs"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.catAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:624` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.catAttrs`, `lib.catAttrs`

noogle: https://noogle.dev/f/lib/attrsets/catAttrs/

Collect each attribute named `attr` from a list of attribute
sets.  Sets that don't contain the named attribute are ignored.

# Inputs

`attr`

: The attribute name to get out of the sets.

`list`

: The list of attribute sets to go through

# Type

```
catAttrs :: String -> [{ [String] :: a }] -> [a]
```

# Examples
:::{.example}
## `lib.attrsets.catAttrs` usage example

```nix
catAttrs "a" [{a = 1;} {b = 0;} {a = 2;}]
=> [1 2]
```

:::
