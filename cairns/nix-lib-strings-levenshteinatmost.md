+++
name = "nix-lib-strings-levenshteinatmost"
description = "lib.strings.levenshteinAtMost -- Returns whether the levenshtein distance between two strings `a` and `b` is at most some value `k`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-levenshteinatmost"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.levenshteinAtMost

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:3149` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/levenshteinAtMost/

Returns whether the levenshtein distance between two strings `a` and `b` is at most some value `k`.

Complexity is O(min(n,m)) for k <= 2 and O(n*m) otherwise

# Inputs

`k`
: Distance threshold

`a`
: String `a`

`b`
: String `b`

# Type

```
levenshteinAtMost :: Int -> String -> String -> Bool
```

# Examples
:::{.example}
## `lib.strings.levenshteinAtMost` usage example

```nix
levenshteinAtMost 0 "foo" "foo"
=> true
levenshteinAtMost 1 "foo" "boa"
=> false
levenshteinAtMost 2 "foo" "boa"
=> true
levenshteinAtMost 2 "This is a sentence" "this is a sentense."
=> false
levenshteinAtMost 3 "This is a sentence" "this is a sentense."
=> true
```

:::
