+++
name = "nix-lib-lists-listdfs"
description = "lib.lists.listDfs -- Depth-First Search (DFS) for lists `list != []`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-listdfs", "lib-listdfs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.listDfs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1192` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.listDfs`

noogle: https://noogle.dev/f/lib/lists/listDfs/

Depth-First Search (DFS) for lists `list != []`.

`before a b == true` means that `b` depends on `a` (there's an
edge from `b` to `a`).

# Inputs

`stopOnCycles`

: 1\. Function argument

`before`

: 2\. Function argument

`list`

: 3\. Function argument

# Type

```
listDfs :: Bool -> (a -> a -> Bool) -> [a] -> ({ minimal :: a; visited :: [a]; rest :: [a]; } | { cycle :: a; loops :: [a]; visited :: [a]; rest :: [a]; })
```

# Examples
:::{.example}
## `lib.lists.listDfs` usage example

```nix
listDfs true hasPrefix [ "/home/user" "other" "/" "/home" ]
  == { minimal = "/";                  # minimal element
       visited = [ "/home/user" ];     # seen elements (in reverse order)
       rest    = [ "/home" "other" ];  # everything else
     }

listDfs true hasPrefix [ "/home/user" "other" "/" "/home" "/" ]
  == { cycle   = "/";                  # cycle encountered at this element
       loops   = [ "/" ];              # and continues to these elements
       visited = [ "/" "/home/user" ]; # elements leading to the cycle (in reverse order)
       rest    = [ "/home" "other" ];  # everything else
```

:::
