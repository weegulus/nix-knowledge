+++
name = "nix-lib-trivial-tohexstring"
description = "lib.trivial.toHexString -- Convert the given positive integer to a string of its hexadecimal representation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-tohexstring", "lib-tohexstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.toHexString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1292` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toHexString`

noogle: https://noogle.dev/f/lib/trivial/toHexString/

Convert the given positive integer to a string of its hexadecimal
representation.

# Type

```
toHexString :: Int -> String
```

# Examples
:::{.example}
## `lib.trivial.toHexString` usage example

```nix
toHexString 0 => "0"

toHexString 16 => "10"

toHexString 250 => "FA"
```
:::
