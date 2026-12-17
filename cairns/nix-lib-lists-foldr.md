+++
name = "nix-lib-lists-foldr"
description = "lib.lists.foldr -- “right fold” a binary function `op` between successive elements of `list` with `nul` as the starting value, i.e., `foldr op nul [x_1 x_2 ..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-foldr", "lib-foldr"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.foldr

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:137` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.foldr`

noogle: https://noogle.dev/f/lib/lists/foldr/

“right fold” a binary function `op` between successive elements of
`list` with `nul` as the starting value, i.e.,
`foldr op nul [x_1 x_2 ... x_n] == op x_1 (op x_2 ... (op x_n nul))`.

# Inputs

`op`

: 1\. Function argument

`nul`

: 2\. Function argument

`list`

: 3\. Function argument

# Type

```
foldr :: (a -> b -> b) -> b -> [a] -> b
```

# Examples
:::{.example}
## `lib.lists.foldr` usage example

```nix
concat = foldr (a: b: a + b) "z"
concat [ "a" "b" "c" ]
=> "abcz"
# different types
strange = foldr (int: str: toString (int + 1) + str) "a"
strange [ 1 2 3 4 ]
=> "2345a"
```

:::
