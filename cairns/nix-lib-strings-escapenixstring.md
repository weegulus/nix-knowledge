+++
name = "nix-lib-strings-escapenixstring"
description = "lib.strings.escapeNixString -- Turn a string `s` into a Nix expression representing that string Inputs `s` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escapenixstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeNixString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1444` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/escapeNixString/

Turn a string `s` into a Nix expression representing that string

# Inputs

`s`
: 1\. Function argument

# Type

```
escapeNixString :: String -> String
```

# Examples
:::{.example}
## `lib.strings.escapeNixString` usage example

```nix
escapeNixString "hello\${}\n"
=> "\"hello\\\${}\\n\""
```

:::
