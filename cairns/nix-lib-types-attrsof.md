+++
name = "nix-lib-types-attrsof"
description = "lib.types.attrsOf -- `types.attrsOf` *`t`* _Shorthand for `types.attrsWith { lazy = false; elemType = t; }`._ An attribute set where all the values are of *`t`* type."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-attrsof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.attrsOf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1316` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/attrsOf/

`types.attrsOf` *`t`*

_Shorthand for `types.attrsWith { lazy = false; elemType = t; }`._

An attribute set where all the values are of *`t`* type.

This type is *strict* in its values, which in turn means attributes cannot depend on other attributes.
See [`lazy` in `attrsWith`](#sec-option-types-composed-attrsWith-lazy).
