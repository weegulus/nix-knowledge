+++
name = "nix-lib-types-lazyattrsof"
description = "lib.types.lazyAttrsOf -- `types.lazyAttrsOf` *`t`* _Shorthand for `types.attrsWith { lazy = true; elemType = t; }`._ An attribute set where all the values are of *`t`* type."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-lazyattrsof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.lazyAttrsOf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1328` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/lazyAttrsOf/

`types.lazyAttrsOf` *`t`*

_Shorthand for `types.attrsWith { lazy = true; elemType = t; }`._

An attribute set where all the values are of *`t`* type.

This is the lazy version of `types.attrsOf`, allowing attributes to depend on each other, at the cost of potentially containing more attributes than desirable.
See [`lazy` in `attrsWith`](#sec-option-types-composed-attrsWith-lazy).
