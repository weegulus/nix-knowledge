+++
name = "nix-lib-strings-hassuffix"
description = "lib.strings.hasSuffix -- Determine whether a string has given suffix."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-hassuffix", "lib-hassuffix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.hasSuffix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:885` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.hasSuffix`

noogle: https://noogle.dev/f/lib/strings/hasSuffix/

Determine whether a string has given suffix.

# Inputs

`suffix`
: Suffix to check for

`content`
: Input string

# Type

```
hasSuffix :: String -> String -> Bool
```

# Examples
:::{.example}
## `lib.strings.hasSuffix` usage example

```nix
hasSuffix "foo" "foobar"
=> false
hasSuffix "foo" "barfoo"
=> true
```

:::
