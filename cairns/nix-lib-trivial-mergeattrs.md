+++
name = "nix-lib-trivial-mergeattrs"
description = "lib.trivial.mergeAttrs -- Merge two attribute sets shallowly, right side trumps left Inputs `x` : Left attribute set `y` : Right attribute set (higher precedence for equal keys) Type"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-mergeattrs", "lib-mergeattrby-cfg", "lib-mergeattrby-flags", "lib-mergeattrby-meta", "lib-mergeattrby-passthru", "lib-mergeattrs", "lib-misc-mergeattrby-cfg", "lib-misc-mergeattrby-flags", "lib-misc-mergeattrby-meta", "lib-misc-mergeattrby-passthru"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.mergeAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:340` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mergeAttrBy.cfg`, `lib.mergeAttrBy.flags`, `lib.mergeAttrBy.meta`, `lib.mergeAttrBy.passthru`, `lib.mergeAttrs`, `lib.misc.mergeAttrBy.cfg`, `lib.misc.mergeAttrBy.flags`, `lib.misc.mergeAttrBy.meta`, `lib.misc.mergeAttrBy.passthru`

noogle: https://noogle.dev/f/lib/trivial/mergeAttrs/

Merge two attribute sets shallowly, right side trumps left

# Inputs

`x`

: Left attribute set

`y`

: Right attribute set (higher precedence for equal keys)

# Type

```
mergeAttrs :: AttrSet -> AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.trivial.mergeAttrs` usage example

```nix
mergeAttrs { a = 1; b = 2; } { b = 3; c = 4; }
=> { a = 1; b = 3; c = 4; }
```

:::
