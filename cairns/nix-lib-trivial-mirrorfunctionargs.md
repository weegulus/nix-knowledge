+++
name = "nix-lib-trivial-mirrorfunctionargs"
description = "lib.trivial.mirrorFunctionArgs -- `mirrorFunctionArgs f g` creates a new function `g'` with the same behavior as `g` (`g' x == g x`) but its function arguments mirroring `f` (`lib.functionArgs g' == lib.functionArgs f`)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-mirrorfunctionargs", "lib-mirrorfunctionargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.mirrorFunctionArgs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1202` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mirrorFunctionArgs`

noogle: https://noogle.dev/f/lib/trivial/mirrorFunctionArgs/

`mirrorFunctionArgs f g` creates a new function `g'` with the same behavior as `g` (`g' x == g x`)
but its function arguments mirroring `f` (`lib.functionArgs g' == lib.functionArgs f`).

# Inputs

`f`

: Function to provide the argument metadata

`g`

: Function to set the argument metadata to

# Type

```
mirrorFunctionArgs :: (a -> b) -> (a -> c) -> (a -> c)
```

# Examples
:::{.example}
## `lib.trivial.mirrorFunctionArgs` usage example

```nix
addab = {a, b}: a + b
addab { a = 2; b = 4; }
=> 6
lib.functionArgs addab
=> { a = false; b = false; }
addab1 = attrs: addab attrs + 1
addab1 { a = 2; b = 4; }
=> 7
lib.functionArgs addab1
=> { }
addab1' = lib.mirrorFunctionArgs addab addab1
addab1' { a = 2; b = 4; }
=> 7
lib.functionArgs addab1'
=> { a = false; b = false; }
```

:::
