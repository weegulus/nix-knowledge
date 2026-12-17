+++
name = "nix-lib-lists-foldl"
description = "lib.lists.foldl -- “left fold”, like `foldr`, but from the left: `foldl op nul [x_1 x_2 ..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-foldl", "lib-foldl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.foldl

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:191` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.foldl`

noogle: https://noogle.dev/f/lib/lists/foldl/

“left fold”, like `foldr`, but from the left:

`foldl op nul [x_1 x_2 ... x_n] == op (... (op (op nul x_1) x_2) ... x_n)`.

# Inputs

`op`

: 1\. Function argument

`nul`

: 2\. Function argument

`list`

: 3\. Function argument

# Type

```
foldl :: (b -> a -> b) -> b -> [a] -> b
```

# Examples
:::{.example}
## `lib.lists.foldl` usage example

```nix
lconcat = foldl (a: b: a + b) "z"
lconcat [ "a" "b" "c" ]
=> "zabc"
# different types
lstrange = foldl (str: int: str + toString (int + 1)) "a"
lstrange [ 1 2 3 4 ]
=> "a2345"
```

:::
