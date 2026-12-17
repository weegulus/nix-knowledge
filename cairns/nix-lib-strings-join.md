+++
name = "nix-lib-strings-join"
description = "lib.strings.join -- Concatenates a list of strings with a separator between each element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-join", "builtins-concatstringssep", "lib-concatstringssep", "lib-join", "lib-strings-concatstringssep"]
related = ["nix-reference", "nix-builtin-concatstringssep"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.join

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:94` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.concatStringsSep`, `lib.concatStringsSep`, `lib.join`, `lib.strings.concatStringsSep`

noogle: https://noogle.dev/f/lib/strings/join/

Concatenates a list of strings with a separator between each element.

# Inputs

`sep`
: Separator to add between elements

`list`
: List of strings that will be joined

# Type

```
join :: String -> [String] -> String
```

# Examples
:::{.example}
## `lib.strings.join` usage example

```nix
join ", " ["foo" "bar"]
=> "foo, bar"
```

:::
