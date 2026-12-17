+++
name = "nix-lib-strings-concatlines"
description = "lib.strings.concatLines -- Concatenate a list of strings, adding a newline at the end of each one."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatlines", "lib-concatlines"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatLines

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:384` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatLines`

noogle: https://noogle.dev/f/lib/strings/concatLines/

Concatenate a list of strings, adding a newline at the end of each one.

# Inputs

`list`
: List of strings.

# Type

```
concatLines :: [String] -> String
```

# Examples
:::{.example}
## `lib.strings.concatLines` usage example

```nix
concatLines [ "foo" "bar" ]
=> "foo\nbar\n"
```

:::
