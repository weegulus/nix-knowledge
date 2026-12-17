+++
name = "nix-lib-strings-tointbase10"
description = "lib.strings.toIntBase10 -- Parse a string as a base 10 int."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-tointbase10", "lib-tointbase10"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toIntBase10

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2866` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toIntBase10`

noogle: https://noogle.dev/f/lib/strings/toIntBase10/

Parse a string as a base 10 int. This supports parsing of zero-padded integers.

# Inputs

`str`
: A string to be interpreted as an int.

# Type

```
toIntBase10 :: String -> Int
```

# Examples
:::{.example}
## `lib.strings.toIntBase10` usage example

```nix
toIntBase10 "1337"
=> 1337

toIntBase10 "-4"
=> -4

toIntBase10 " 123 "
=> 123

toIntBase10 "00024"
=> 24

toIntBase10 "3.14"
=> error: floating point JSON numbers are not supported
```

:::
