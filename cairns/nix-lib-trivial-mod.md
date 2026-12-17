+++
name = "nix-lib-trivial-mod"
description = "lib.trivial.mod -- Integer modulus Inputs `base` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-mod", "lib-mod"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.mod

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:650` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mod`

noogle: https://noogle.dev/f/lib/trivial/mod/

Integer modulus

# Inputs

`base`

: 1\. Function argument

`int`

: 2\. Function argument

# Type

```
mod :: Int -> Int -> Int
```

# Examples
:::{.example}
## `lib.trivial.mod` usage example

```nix
mod 11 10
=> 1
mod 1 10
=> 1
```

:::
