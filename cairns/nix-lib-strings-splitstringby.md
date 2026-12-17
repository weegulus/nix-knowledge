+++
name = "nix-lib-strings-splitstringby"
description = "lib.strings.splitStringBy -- Splits a string into substrings based on a predicate that examines adjacent characters."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-splitstringby", "lib-splitstringby"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.splitStringBy

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1863` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.splitStringBy`

noogle: https://noogle.dev/f/lib/strings/splitStringBy/

Splits a string into substrings based on a predicate that examines adjacent characters.

This function provides a flexible way to split strings by checking pairs of characters
against a custom predicate function. Unlike simpler splitting functions, this allows
for context-aware splitting based on character transitions and patterns.

# Inputs

`predicate`
: Function that takes two arguments (previous character and current character)
  and returns true when the string should be split at the current position.
  For the first character, previous will be "" (empty string).

`keepSplit`
: Boolean that determines whether the splitting character should be kept as
  part of the result. If true, the character will be included at the beginning
  of the next substring; if false, it will be discarded.

`str`
: The input string to split.

# Return

A list of substrings from the original string, split according to the predicate.

# Type

```
splitStringBy :: (String -> String -> Bool) -> Bool -> String -> [String]
```

# Examples
:::{.example}
## `lib.strings.splitStringBy` usage example

Split on periods and hyphens, discarding the separators:
```nix
splitStringBy (prev: curr: builtins.elem curr [ "." "-" ]) false "foo.bar-baz"
=> [ "foo" "bar" "baz" ]
```

Split on transitions from lowercase to uppercase, keeping the uppercase characters:
```nix
splitStringBy (prev: curr: builtins.match "[a-z]" prev != null && builtins.match "[A-Z]" curr != null) true "fooBarBaz"
=> [ "foo" "Bar" "Baz" ]
```

Handle leading separators correctly:
```nix
splitStringBy (prev: curr: builtins.elem curr [ "." ]) false ".foo.bar.baz"
=> [ "" "foo" "bar" "baz" ]
```

Handle trailing separators correctly:
```nix
splitStringBy (prev: curr: builtins.elem curr [ "." ]) false "foo.bar.baz."
=> [ "foo" "bar" "baz" "" ]
```
:::
