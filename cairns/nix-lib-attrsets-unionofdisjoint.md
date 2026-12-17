+++
name = "nix-lib-attrsets-unionofdisjoint"
description = "lib.attrsets.unionOfDisjoint -- `unionOfDisjoint x y` is equal to `x // y`, but accessing attributes present in both `x` and `y` will throw an error."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-unionofdisjoint"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.unionOfDisjoint

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2254` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/attrsets/unionOfDisjoint/

`unionOfDisjoint x y` is equal to `x // y`, but accessing attributes present
in both `x` and `y` will throw an error.  This operator is commutative, unlike `//`.

# Inputs

`x`

: 1\. Function argument

`y`

: 2\. Function argument

# Type

```
unionOfDisjoint :: AttrSet -> AttrSet -> AttrSet
```
