+++
name = "nix-lib-lists-tolist"
description = "lib.lists.toList -- If argument is a list, return it; else, wrap it in a singleton list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-tolist", "lib-tolist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.toList

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:867` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toList`

noogle: https://noogle.dev/f/lib/lists/toList/

If argument is a list, return it; else, wrap it in a singleton
list. If you're using this, you should almost certainly
reconsider if there isn't a more "well-typed" approach.

# Inputs

`x`

: 1\. Function argument

# Type

```
toList :: (a | [a]) -> [a]
```

# Examples
:::{.example}
## `lib.lists.toList` usage example

```nix
toList [ 1 2 ]
=> [ 1 2 ]
toList "hi"
=> [ "hi" ]
```

:::
