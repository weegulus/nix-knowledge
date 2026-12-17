+++
name = "nix-lib-strings-replacestring"
description = "lib.strings.replaceString -- Given string `s`, replace every occurrence of the string `from` with the string `to`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-replacestring", "lib-replacestring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.replaceString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:419` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.replaceString`

noogle: https://noogle.dev/f/lib/strings/replaceString/

Given string `s`, replace every occurrence of the string `from` with the string `to`.

# Inputs

`from`
: The string to be replaced

`to`
: The string to replace with

`s`
: The original string where replacements will be made

# Type

```
replaceString :: String -> String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.replaceString` usage example

```nix
replaceString "world" "Nix" "Hello, world!"
=> "Hello, Nix!"
replaceString "." "_" "v1.2.3"
=> "v1_2_3"
```

:::
