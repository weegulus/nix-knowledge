+++
name = "nix-lib-strings-concatmapstringssep"
description = "lib.strings.concatMapStringsSep -- Maps a function over a list of strings and then concatenates the result with the specified separator interspersed between elements."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatmapstringssep", "lib-concatmapstringssep"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatMapStringsSep

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:282` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatMapStringsSep`

noogle: https://noogle.dev/f/lib/strings/concatMapStringsSep/

Maps a function over a list of strings and then concatenates the
result with the specified separator interspersed between
elements.

# Inputs

`sep`
: Separator to add between elements

`f`
: Function to map over the list

`list`
: List of input strings

# Type

```
concatMapStringsSep :: String -> (a -> String) -> [a] -> String
```

# Examples
:::{.example}
## `lib.strings.concatMapStringsSep` usage example

```nix
concatMapStringsSep "-" (x: toUpper x)  ["foo" "bar" "baz"]
=> "FOO-BAR-BAZ"
```

:::
