+++
name = "nix-lib-attrsets-overrideexisting"
description = "lib.attrsets.overrideExisting -- Override only the attributes that are already present in the old set useful for deep-overriding."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-overrideexisting", "lib-overrideexisting"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.overrideExisting

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1858` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.overrideExisting`

noogle: https://noogle.dev/f/lib/attrsets/overrideExisting/

Override only the attributes that are already present in the old set
useful for deep-overriding.

# Inputs

`old`

: Original attribute set

`new`

: Attribute set with attributes to override in `old`.

# Type

```
overrideExisting :: AttrSet -> AttrSet -> AttrSet
```

# Examples
:::{.example}
## `lib.attrsets.overrideExisting` usage example

```nix
overrideExisting {} { a = 1; }
=> {}
overrideExisting { b = 2; } { a = 1; }
=> { b = 2; }
overrideExisting { a = 3; b = 2; } { a = 1; }
=> { a = 1; b = 2; }
```

:::
