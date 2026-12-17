+++
name = "nix-lib-strings-toupper"
description = "lib.strings.toUpper -- Converts an ASCII string `s` to upper-case."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-toupper", "lib-toupper"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toUpper

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1608` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toUpper`

noogle: https://noogle.dev/f/lib/strings/toUpper/

Converts an ASCII string `s` to upper-case.

# Inputs

`s`
: The string to convert to upper-case.

# Type

```
toUpper :: String -> String
```

# Examples
:::{.example}
## `lib.strings.toUpper` usage example

```nix
toUpper "home"
=> "HOME"
```

:::
