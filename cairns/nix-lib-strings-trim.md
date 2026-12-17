+++
name = "nix-lib-strings-trim"
description = "lib.strings.trim -- Remove leading and trailing whitespace from a string `s`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-trim", "lib-trim"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.trim

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:486` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.trim`

noogle: https://noogle.dev/f/lib/strings/trim/

Remove leading and trailing whitespace from a string `s`.

Whitespace is defined as any of the following characters:
  " ", "\t" "\r" "\n"

# Inputs

`s`
: The string to trim

# Type

```
trim :: String -> String
```

# Examples
:::{.example}
## `lib.strings.trim` usage example

```nix
trim "   hello, world!   "
=> "hello, world!"
```

:::
