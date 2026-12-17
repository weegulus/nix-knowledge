+++
name = "nix-lib-strings-escapeshellarg"
description = "lib.strings.escapeShellArg -- Quote `string` to be used safely within the Bourne shell if it has any special characters."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-escapeshellarg", "lib-escapeshellarg"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.escapeShellArg

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1252` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.escapeShellArg`

noogle: https://noogle.dev/f/lib/strings/escapeShellArg/

Quote `string` to be used safely within the Bourne shell if it has any
special characters. Prior to escaping, if `string` is a path literal, copy
it into the store; otherwise, coerce `string` to a string via `toString` if
it is not one.

# Inputs

`string`
: 1\. Function argument

# Type

```
escapeShellArg :: a -> String
```

# Examples
:::{.example}
## `lib.strings.escapeShellArg` usage example

```nix
escapeShellArg "esc'ape\nme"
=> "'esc'\\''ape\nme'"
```

:::
