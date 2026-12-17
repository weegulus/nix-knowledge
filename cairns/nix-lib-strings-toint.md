+++
name = "nix-lib-strings-toint"
description = "lib.strings.toInt -- Parse a string as an int."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-toint", "lib-toint"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toInt

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2796` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toInt`

noogle: https://noogle.dev/f/lib/strings/toInt/

Parse a string as an int. Does not support parsing of integers with preceding zero due to
ambiguity between zero-padded and octal numbers. See `toIntBase10`.

# Inputs

`str`
: A string to be interpreted as an int.

# Type

```
toInt :: String -> Int
```

# Examples
:::{.example}
## `lib.strings.toInt` usage example

```nix
toInt "1337"
=> 1337

toInt "-4"
=> -4

toInt " 123 "
=> 123

toInt "00024"
=> error: Ambiguity in interpretation of 00024 between octal and zero padded integer.

toInt "3.14"
=> error: floating point JSON numbers are not supported
```

:::
