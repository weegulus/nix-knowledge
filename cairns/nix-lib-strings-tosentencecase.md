+++
name = "nix-lib-strings-tosentencecase"
description = "lib.strings.toSentenceCase -- Converts the first character of a string `s` to upper-case and leaves the remainder lower-case."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-tosentencecase", "lib-tosentencecase"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toSentenceCase

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1636` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toSentenceCase`

noogle: https://noogle.dev/f/lib/strings/toSentenceCase/

Converts the first character of a string `s` to upper-case and leaves the
remainder lower-case.

# Inputs

`str`
: The string to convert to sentence case.

# Type

```
toSentenceCase :: String -> String
```

# Examples
:::{.example}
## `lib.strings.toSentenceCase` usage example

```nix
toSentenceCase "welcome Home"
=> "Welcome home"
```

:::
