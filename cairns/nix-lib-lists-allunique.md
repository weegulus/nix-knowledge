+++
name = "nix-lib-lists-allunique"
description = "lib.lists.allUnique -- Check if list contains only unique elements."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-allunique", "lib-allunique"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.allUnique

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:2048` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.allUnique`

noogle: https://noogle.dev/f/lib/lists/allUnique/

Check if list contains only unique elements. O(n^2) complexity.

# Inputs

`list`

: 1\. Function argument

# Type

```
allUnique :: [a] -> Bool
```

# Examples
:::{.example}
## `lib.lists.allUnique` usage example

```nix
allUnique [ 3 2 3 4 ]
=> false
allUnique [ 3 2 4 1 ]
=> true
```

:::
