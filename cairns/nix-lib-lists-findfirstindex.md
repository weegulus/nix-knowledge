+++
name = "nix-lib-lists-findfirstindex"
description = "lib.lists.findFirstIndex -- Find the first index in the list matching the specified predicate or return `default` if no such element exists."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-findfirstindex"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.findFirstIndex

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:574` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/lists/findFirstIndex/

Find the first index in the list matching the specified
predicate or return `default` if no such element exists.

# Inputs

`pred`

: Predicate

`default`

: Default value to return

`list`

: Input list

# Type

```
findFirstIndex :: (a -> Bool) -> b -> [a] -> (Int | b)
```

# Examples
:::{.example}
## `lib.lists.findFirstIndex` usage example

```nix
findFirstIndex (x: x > 3) null [ 0 6 4 ]
=> 1
findFirstIndex (x: x > 9) null [ 0 6 4 ]
=> null
```

:::
