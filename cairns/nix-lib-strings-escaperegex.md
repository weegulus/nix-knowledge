+++
name = "nix-lib-strings-escaperegex"
description = "lib.strings.escapeRegex -- Turn a string `s` into an exact regular expression Inputs `s` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escaperegex", "lib-escaperegex"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeRegex

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1475` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.escapeRegex`

noogle: https://noogle.dev/f/lib/strings/escapeRegex/

Turn a string `s` into an exact regular expression

# Inputs

`s`
: 1\. Function argument

# Type

```
escapeRegex :: String -> String
```

# Examples
:::{.example}
## `lib.strings.escapeRegex` usage example

```nix
escapeRegex "[^a-z]*"
=> "\\[\\^a-z]\\*"
```

:::
