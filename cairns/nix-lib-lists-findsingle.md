+++
name = "nix-lib-lists-findsingle"
description = "lib.lists.findSingle -- Find the sole element in the list matching the specified predicate."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-findsingle", "lib-findsingle"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.findSingle

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:524` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.findSingle`

noogle: https://noogle.dev/f/lib/lists/findSingle/

Find the sole element in the list matching the specified
predicate.

Returns `default` if no such element exists, or
`multiple` if there are multiple matching elements.

# Inputs

`pred`

: Predicate

`default`

: Default value to return if element was not found.

`multiple`

: Default value to return if more than one element was found

`list`

: Input list

# Type

```
findSingle :: (a -> Bool) -> a -> a -> [a] -> a
```

# Examples
:::{.example}
## `lib.lists.findSingle` usage example

```nix
findSingle (x: x == 3) "none" "multiple" [ 1 3 3 ]
=> "multiple"
findSingle (x: x == 3) "none" "multiple" [ 1 3 ]
=> 3
findSingle (x: x == 3) "none" "multiple" [ 1 9 ]
=> "none"
```

:::
