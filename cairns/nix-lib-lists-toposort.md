+++
name = "nix-lib-lists-toposort"
description = "lib.lists.toposort -- Sort a list based on a partial ordering using DFS."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-toposort", "lib-toposort"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.toposort

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1263` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toposort`

noogle: https://noogle.dev/f/lib/lists/toposort/

Sort a list based on a partial ordering using DFS. This
implementation is O(N^2), if your ordering is linear, use `sort`
instead.

`before a b == true` means that `b` should be after `a`
in the result.

# Inputs

`before`

: 1\. Function argument

`list`

: 2\. Function argument

# Type

```
toposort :: (a -> a -> Bool) -> [a] -> ({ result :: [a]; } | { cycle :: [a]; loops :: [a]; })
```

# Examples
:::{.example}
## `lib.lists.toposort` usage example

```nix
toposort hasPrefix [ "/home/user" "other" "/" "/home" ]
  == { result = [ "/" "/home" "/home/user" "other" ]; }

toposort hasPrefix [ "/home/user" "other" "/" "/home" "/" ]
  == { cycle = [ "/home/user" "/" "/" ]; # path leading to a cycle
       loops = [ "/" ]; }                # loops back to these elements

toposort hasPrefix [ "other" "/home/user" "/home" "/" ]
  == { result = [ "other" "/" "/home" "/home/user" ]; }

toposort (a: b: a < b) [ 3 2 1 ] == { result = [ 1 2 3 ]; }
```

:::
