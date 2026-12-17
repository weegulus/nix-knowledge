+++
name = "nix-lib-strings-trimwith"
description = "lib.strings.trimWith -- Remove leading and/or trailing whitespace from a string `s`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-trimwith", "lib-trimwith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.trimWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:530` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.trimWith`

noogle: https://noogle.dev/f/lib/strings/trimWith/

Remove leading and/or trailing whitespace from a string `s`.

To remove both leading and trailing whitespace, you can also use [`trim`](#function-library-lib.strings.trim)

Whitespace is defined as any of the following characters:
  " ", "\t" "\r" "\n"

# Inputs

`config` (Attribute set)
: `start`
  : Whether to trim leading whitespace (`false` by default)

: `end`
  : Whether to trim trailing whitespace (`false` by default)

`s`
: The string to trim

# Type

```
trimWith :: { start :: Bool; end :: Bool; } -> String -> String
```

# Examples
:::{.example}
## `lib.strings.trimWith` usage example

```nix
trimWith { start = true; } "   hello, world!   "}
=> "hello, world!   "

trimWith { end = true; } "   hello, world!   "}
=> "   hello, world!"
```
:::
