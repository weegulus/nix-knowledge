+++
name = "nix-lib-attrsets-recurseintoattrs"
description = "lib.attrsets.recurseIntoAttrs -- Make various Nix tools consider the contents of the resulting attribute set when looking for what to build, find, etc."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-recurseintoattrs", "lib-recurseintoattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.recurseIntoAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2203` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.recurseIntoAttrs`

noogle: https://noogle.dev/f/lib/attrsets/recurseIntoAttrs/

Make various Nix tools consider the contents of the resulting
attribute set when looking for what to build, find, etc.

This function only affects a single attribute set; it does not
apply itself recursively for nested attribute sets.

# Inputs

`attrs`

: An attribute set to scan for derivations.

# Type

```
recurseIntoAttrs :: AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.recurseIntoAttrs` usage example

```nix
{ pkgs ? import <nixpkgs> {} }:
{
  myTools = pkgs.lib.recurseIntoAttrs {
    inherit (pkgs) hello figlet;
  };
}
```

:::
