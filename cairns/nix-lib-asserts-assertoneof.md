+++
name = "nix-lib-asserts-assertoneof"
description = "lib.asserts.assertOneOf -- Specialized `assertMsg` for checking if `val` is one of the elements of the list `xs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-asserts-assertoneof", "lib-assertoneof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.asserts.assertOneOf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/asserts.nix:94` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.assertOneOf`

noogle: https://noogle.dev/f/lib/asserts/assertOneOf/

Specialized `assertMsg` for checking if `val` is one of the elements
of the list `xs`. Useful for checking enums.

# Inputs

`name`

: The name of the variable the user entered `val` into, for inclusion in the error message

`val`

: The value of what the user provided, to be compared against the values in `xs`

`xs`

: The list of valid values

# Type

```
assertOneOf :: String -> ComparableVal -> [ComparableVal] -> Bool
```

# Examples
:::{.example}
## `lib.asserts.assertOneOf` usage example

```nix
let sslLibrary = "libressl";
in assertOneOf "sslLibrary" sslLibrary [ "openssl" "bearssl" ]
stderr> error: sslLibrary must be one of [
stderr>   "openssl"
stderr>   "bearssl"
stderr> ], but is: "libressl"
```

:::
