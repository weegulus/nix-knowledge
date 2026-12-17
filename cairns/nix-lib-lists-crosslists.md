+++
name = "nix-lib-lists-crosslists"
description = "lib.lists.crossLists -- Returns the image of the cross product of some lists by a function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-crosslists", "lib-crosslists"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.crossLists

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1949` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.crossLists`

noogle: https://noogle.dev/f/lib/lists/crossLists/

Returns the image of the cross product of some lists by a function.

# Examples
:::{.example}
## `lib.lists.crossLists` usage example

```nix
crossLists (x: y: "${toString x}${toString y}") [[1 2] [3 4]]
=> [ "13" "14" "23" "24" ]
```

If you have an attrset already, consider mapCartesianProduct:

```nix
mapCartesianProduct (x: "${toString x.a}${toString x.b}") { a = [1 2]; b = [3 4]; }
=> [ "13" "14" "23" "24" ]
```
:::
