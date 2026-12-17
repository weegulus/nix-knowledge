+++
name = "nix-lib-strings-fixedwidthstring"
description = "lib.strings.fixedWidthString -- Create a fixed width string with additional prefix to match required width."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-fixedwidthstring", "lib-fixedwidthstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.fixedWidthString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2579` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.fixedWidthString`

noogle: https://noogle.dev/f/lib/strings/fixedWidthString/

Create a fixed width string with additional prefix to match
required width.

This function will fail if the input string is longer than the
requested length.

# Inputs

`width`
: 1\. Function argument

`filler`
: 2\. Function argument

`str`
: 3\. Function argument

# Type

```
fixedWidthString :: Int -> String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.fixedWidthString` usage example

```nix
fixedWidthString 5 "0" (toString 15)
=> "00015"
```

:::
