+++
name = "nix-lib-strings-escapenixidentifier"
description = "lib.strings.escapeNixIdentifier -- Quotes a string `s` if it can't be used as an identifier directly."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escapenixidentifier"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeNixIdentifier

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1504` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/escapeNixIdentifier/

Quotes a string `s` if it can't be used as an identifier directly.

# Inputs

`s`
: 1\. Function argument

# Type

```
escapeNixIdentifier :: String -> String
```

# Examples
:::{.example}
## `lib.strings.escapeNixIdentifier` usage example

```nix
escapeNixIdentifier "hello"
=> "hello"
escapeNixIdentifier "0abc"
=> "\"0abc\""
```

:::
