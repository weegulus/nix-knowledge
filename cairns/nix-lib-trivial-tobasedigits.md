+++
name = "nix-lib-trivial-tobasedigits"
description = "lib.trivial.toBaseDigits -- `toBaseDigits base i` converts the positive integer `i` to a list of its digits in the given base."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-tobasedigits", "lib-tobasedigits"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.toBaseDigits

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1339` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toBaseDigits`

noogle: https://noogle.dev/f/lib/trivial/toBaseDigits/

`toBaseDigits base i` converts the positive integer `i` to a list of its
digits in the given base.

# Inputs

`base`

: 1\. Function argument

`i`

: 2\. Function argument

# Type

```
toBaseDigits :: Int -> Int -> [Int]
```

# Examples
:::{.example}
## `lib.trivial.toBaseDigits`

```nix
toBaseDigits 10 123 => [ 1 2 3 ]

toBaseDigits 2 6 => [ 1 1 0 ]

toBaseDigits 16 250 => [ 15 10 ]
```
:::
