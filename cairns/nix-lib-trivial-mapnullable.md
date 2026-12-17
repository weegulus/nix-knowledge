+++
name = "nix-lib-trivial-mapnullable"
description = "lib.trivial.mapNullable -- Apply function if the supplied argument is non-null."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-mapnullable", "lib-mapnullable"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.mapNullable

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:448` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mapNullable`

noogle: https://noogle.dev/f/lib/trivial/mapNullable/

Apply function if the supplied argument is non-null.

# Inputs

`f`

: Function to call

`a`

: Argument to check for null before passing it to `f`

# Type

```
mapNullable :: (a -> b) -> (a | Null) -> (b | Null)
```

# Examples
:::{.example}
## `lib.trivial.mapNullable` usage example

```nix
mapNullable (x: x+1) null
=> null
mapNullable (x: x+1) 22
=> 23
```

:::
