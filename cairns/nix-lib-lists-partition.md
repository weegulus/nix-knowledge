+++
name = "nix-lib-lists-partition"
description = "lib.lists.partition -- Splits the elements of a list in two lists, `right` and `wrong`, depending on the evaluation of a predicate."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-partition", "builtins-partition", "lib-partition"]
related = ["nix-reference", "nix-builtin-partition"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.partition

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:968` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.partition`, `lib.partition`

noogle: https://noogle.dev/f/lib/lists/partition/

Splits the elements of a list in two lists, `right` and
`wrong`, depending on the evaluation of a predicate.

# Inputs

`pred`

: Predicate

`list`

: Input list

# Type

```
partition :: (a -> Bool) -> [a] -> { right :: [a]; wrong :: [a]; }
```

# Examples
:::{.example}
## `lib.lists.partition` usage example

```nix
partition (x: x > 2) [ 5 1 2 3 4 ]
=> { right = [ 5 3 4 ]; wrong = [ 1 2 ]; }
```

:::
