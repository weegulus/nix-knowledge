+++
name = "nix-lib-strings-escape"
description = "lib.strings.escape -- Escape occurrence of the elements of `list` in `string` by prefixing it with a backslash."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escape", "lib-escape"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escape

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1084` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.escape`

noogle: https://noogle.dev/f/lib/strings/escape/

Escape occurrence of the elements of `list` in `string` by
prefixing it with a backslash.

# Inputs

`list`
: 1\. Function argument

`string`
: 2\. Function argument

# Type

```
escape :: [String] -> String -> String
```

# Examples
:::{.example}
## `lib.strings.escape` usage example

```nix
escape ["(" ")"] "(foo)"
=> "\\(foo\\)"
```

:::
