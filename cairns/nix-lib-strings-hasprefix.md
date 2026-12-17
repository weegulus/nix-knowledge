+++
name = "nix-lib-strings-hasprefix"
description = "lib.strings.hasPrefix -- Determine whether a string has given prefix."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-hasprefix", "lib-hasprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.hasPrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:841` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.hasPrefix`

noogle: https://noogle.dev/f/lib/strings/hasPrefix/

Determine whether a string has given prefix.

# Inputs

`pref`
: Prefix to check for

`str`
: Input string

# Type

```
hasPrefix :: String -> String -> Bool
```

# Examples
:::{.example}
## `lib.strings.hasPrefix` usage example

```nix
hasPrefix "foo" "foobar"
=> true
hasPrefix "foo" "barfoo"
=> false
```

:::
