+++
name = "nix-lib-lists-findfirst"
description = "lib.lists.findFirst -- Find the first element in the list matching the specified predicate or return `default` if no such element exists."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-findfirst", "lib-findfirst"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.findFirst

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:644` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.findFirst`

noogle: https://noogle.dev/f/lib/lists/findFirst/

Find the first element in the list matching the specified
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
findFirst :: (a -> Bool) -> a -> [a] -> a
```

# Examples
:::{.example}
## `lib.lists.findFirst` usage example

```nix
findFirst (x: x > 3) 7 [ 1 6 4 ]
=> 6
findFirst (x: x > 9) 7 [ 1 6 4 ]
=> 7
```

:::
