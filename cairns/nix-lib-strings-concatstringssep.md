+++
name = "nix-lib-strings-concatstringssep"
description = "lib.strings.concatStringsSep -- Concatenate a list of strings with a separator between each element Inputs `sep` : Separator to add between elements `list` : List of input strings Type"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatstringssep", "builtins-concatstringssep", "lib-concatstringssep", "lib-join", "lib-strings-join"]
related = ["nix-reference", "nix-builtin-concatstringssep"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatStringsSep

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:247` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.concatStringsSep`, `lib.concatStringsSep`, `lib.join`, `lib.strings.join`

noogle: https://noogle.dev/f/lib/strings/concatStringsSep/

Concatenate a list of strings with a separator between each element

# Inputs

`sep`
: Separator to add between elements

`list`
: List of input strings

# Type

```
concatStringsSep :: String -> [String] -> String
```

# Examples
:::{.example}
## `lib.strings.concatStringsSep` usage example

```nix
concatStringsSep "/" ["usr" "local" "bin"]
=> "usr/local/bin"
```

:::
