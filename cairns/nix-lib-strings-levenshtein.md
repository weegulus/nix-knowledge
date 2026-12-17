+++
name = "nix-lib-strings-levenshtein"
description = "lib.strings.levenshtein -- Computes the Levenshtein distance between two strings `a` and `b`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-levenshtein"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.levenshtein

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:3024` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/levenshtein/

Computes the Levenshtein distance between two strings `a` and `b`.

Complexity O(n*m) where n and m are the lengths of the strings.
Algorithm adjusted from [this stackoverflow comment](https://stackoverflow.com/a/9750974/6605742)

# Inputs

`a`
: 1\. Function argument

`b`
: 2\. Function argument

# Type

```
levenshtein :: String -> String -> Int
```

# Examples
:::{.example}
## `lib.strings.levenshtein` usage example

```nix
levenshtein "foo" "foo"
=> 0
levenshtein "book" "hook"
=> 1
levenshtein "hello" "Heyo"
=> 3
```

:::
