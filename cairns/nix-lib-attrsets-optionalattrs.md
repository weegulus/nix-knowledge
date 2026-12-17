+++
name = "nix-lib-attrsets-optionalattrs"
description = "lib.attrsets.optionalAttrs -- If `cond` is true, return the attribute set `as`, otherwise an empty attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-optionalattrs", "lib-optionalattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.optionalAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1479` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.optionalAttrs`

noogle: https://noogle.dev/f/lib/attrsets/optionalAttrs/

If `cond` is true, return the attribute set `as`,
otherwise an empty attribute set.

# Inputs

`cond`

: Condition under which the `as` attribute set is returned.

`as`

: The attribute set to return if `cond` is `true`.

# Type

```
optionalAttrs :: Bool -> AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.optionalAttrs` usage example

```nix
optionalAttrs (true) { my = "set"; }
=> { my = "set"; }
optionalAttrs (false) { my = "set"; }
=> { }
```

:::
