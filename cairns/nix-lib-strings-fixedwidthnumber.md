+++
name = "nix-lib-strings-fixedwidthnumber"
description = "lib.strings.fixedWidthNumber -- Format a number adding leading zeroes up to fixed width."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-fixedwidthnumber", "lib-fixedwidthnumber"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.fixedWidthNumber

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2618` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.fixedWidthNumber`

noogle: https://noogle.dev/f/lib/strings/fixedWidthNumber/

Format a number adding leading zeroes up to fixed width.

# Inputs

`width`
: 1\. Function argument

`n`
: 2\. Function argument

# Type

```
fixedWidthNumber :: Int -> Int -> String
```

# Examples
:::{.example}
## `lib.strings.fixedWidthNumber` usage example

```nix
fixedWidthNumber 5 15
=> "00015"
```

:::
