+++
name = "nix-lib-trivial-fromhexstring"
description = "lib.trivial.fromHexString -- Convert a hexadecimal string to it's integer representation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-fromhexstring", "lib-fromhexstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.fromHexString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1259` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.fromHexString`

noogle: https://noogle.dev/f/lib/trivial/fromHexString/

Convert a hexadecimal string to it's integer representation.

# Type

```
fromHexString :: String -> Int
```

# Examples
:::{.example}
## `lib.trivial.fromHexString` usage examples
```nix
fromHexString "FF"
=> 255

fromHexString "0x7fffffffffffffff"
=> 9223372036854775807
```
:::
