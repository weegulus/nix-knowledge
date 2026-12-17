+++
name = "nix-lib-strings-stringaschars"
description = "lib.strings.stringAsChars -- Manipulate a string character by character and replace them by strings before concatenating the results."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-stringaschars", "lib-stringaschars"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.stringAsChars

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1019` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.stringAsChars`

noogle: https://noogle.dev/f/lib/strings/stringAsChars/

Manipulate a string character by character and replace them by
strings before concatenating the results.

# Inputs

`f`
: Function to map over each individual character

`s`
: Input string

# Type

```
stringAsChars :: (String -> String) -> String -> String
```

# Examples
:::{.example}
## `lib.strings.stringAsChars` usage example

```nix
stringAsChars (x: if x == "a" then "i" else x) "nax"
=> "nix"
```

:::
