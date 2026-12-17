+++
name = "nix-lib-meta-mapderivationattrset"
description = "lib.meta.mapDerivationAttrset -- Apply a function to each derivation and only to derivations in an attrset."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-mapderivationattrset", "lib-mapderivationattrset"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.mapDerivationAttrset

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:183` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapDerivationAttrset`

noogle: https://noogle.dev/f/lib/meta/mapDerivationAttrset/

Apply a function to each derivation and only to derivations in an attrset.

# Inputs

`f`

: 1\. Function argument

`set`

: 2\. Function argument

# Type

```
mapDerivationAttrset :: (Derivation -> a) -> AttrSet -> AttrSet
```
