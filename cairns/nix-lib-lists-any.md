+++
name = "nix-lib-lists-any"
description = "lib.lists.any -- Returns true if function `pred` returns true for at least one element of `list`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-any", "builtins-any", "lib-any"]
related = ["nix-reference", "nix-builtin-any"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.any

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:701` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.any`, `lib.any`

noogle: https://noogle.dev/f/lib/lists/any/

Returns true if function `pred` returns true for at least one
element of `list`.

# Inputs

`pred`

: Predicate

`list`

: Input list

# Type

```
any :: (a -> Bool) -> [a] -> Bool
```

# Examples
:::{.example}
## `lib.lists.any` usage example

```nix
any isString [ 1 "a" { } ]
=> true
any isString [ 1 { } ]
=> false
```

:::
