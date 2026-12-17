+++
name = "nix-lib-strings-concatmapattrsstringsep"
description = "lib.strings.concatMapAttrsStringSep -- Like `concatMapStringsSep` but takes an attribute set instead of a list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatmapattrsstringsep", "lib-concatmapattrsstringsep"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatMapAttrsStringSep

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:355` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatMapAttrsStringSep`

noogle: https://noogle.dev/f/lib/strings/concatMapAttrsStringSep/

Like [`concatMapStringsSep`](#function-library-lib.strings.concatMapStringsSep)
but takes an attribute set instead of a list.

# Inputs

`sep`
: Separator to add between item strings

`f`
: Function that takes each key and value and return a string

`attrs`
: Attribute set to map from

# Type

```
concatMapAttrsStringSep :: String -> (String -> a -> String) -> { [String] :: a } -> String
```

# Examples

:::{.example}
## `lib.strings.concatMapAttrsStringSep` usage example

```nix
concatMapAttrsStringSep "\n" (name: value: "${name}: foo-${value}") { a = "0.1.0"; b = "0.2.0"; }
=> "a: foo-0.1.0\nb: foo-0.2.0"
```

:::
