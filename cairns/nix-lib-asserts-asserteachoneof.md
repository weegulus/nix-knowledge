+++
name = "nix-lib-asserts-asserteachoneof"
description = "lib.asserts.assertEachOneOf -- Specialized `assertMsg` for checking if every one of `vals` is one of the elements of the list `xs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-asserts-asserteachoneof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.asserts.assertEachOneOf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/asserts.nix:142` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/asserts/assertEachOneOf/

Specialized `assertMsg` for checking if every one of `vals` is one of the elements
of the list `xs`. Useful for checking lists of supported attributes.

# Inputs

`name`

: The name of the variable the user entered `val` into, for inclusion in the error message

`vals`

: The list of values of what the user provided, to be compared against the values in `xs`

`xs`

: The list of valid values

# Type

```
assertEachOneOf :: String -> [ComparableVal] -> [ComparableVal] -> Bool
```

# Examples
:::{.example}
## `lib.asserts.assertEachOneOf` usage example

```nix
let sslLibraries = [ "libressl" "bearssl" ];
in assertEachOneOf "sslLibraries" sslLibraries [ "openssl" "bearssl" ]
stderr> error: each element in sslLibraries must be one of [
stderr>   "openssl"
stderr>   "bearssl"
stderr> ], but is: [
stderr>   "libressl"
stderr>   "bearssl"
stderr> ]
```

:::
