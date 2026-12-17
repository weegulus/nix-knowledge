+++
name = "nix-lib-attrsets-concatmapattrs"
description = "lib.attrsets.concatMapAttrs -- Map each attribute in the given set and merge them into a new attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-concatmapattrs", "lib-concatmapattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.concatMapAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:374` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatMapAttrs`

noogle: https://noogle.dev/f/lib/attrsets/concatMapAttrs/

Map each attribute in the given set and merge them into a new attribute set.

# Inputs

`f`

: 1\. Function argument

`v`

: 2\. Function argument

# Type

```
concatMapAttrs :: (String -> Any -> AttrSet) -> AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.concatMapAttrs` usage example

```nix
concatMapAttrs
  (name: value: {
    ${name} = value;
    ${name + value} = value;
  })
  { x = "a"; y = "b"; }
=> { x = "a"; xa = "a"; y = "b"; yb = "b"; }
```

:::
