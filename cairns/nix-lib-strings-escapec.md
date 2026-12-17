+++
name = "nix-lib-strings-escapec"
description = "lib.strings.escapeC -- Escape occurrence of the element of `list` in `string` by converting to its ASCII value and prefixing it with \\\\x."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escapec"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeC

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1116` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/escapeC/

Escape occurrence of the element of `list` in `string` by
converting to its ASCII value and prefixing it with \\x.
Only works for printable ascii characters.

# Inputs

`list`
: 1\. Function argument

`string`
: 2\. Function argument

# Type

```
escapeC :: [String] -> String -> String
```

# Examples
:::{.example}
## `lib.strings.escapeC` usage example

```nix
escapeC [" "] "foo bar"
=> "foo\\x20bar"
```

:::
