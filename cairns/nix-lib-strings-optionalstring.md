+++
name = "nix-lib-strings-optionalstring"
description = "lib.strings.optionalString -- Depending on the boolean `cond`, return either the given string or the empty string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-optionalstring", "lib-optionalstring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.optionalString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:809` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.optionalString`

noogle: https://noogle.dev/f/lib/strings/optionalString/

Depending on the boolean `cond`, return either the given string
or the empty string. Useful to concatenate against a bigger string.

# Inputs

`cond`
: Condition

`string`
: String to return if condition is true

# Type

```
optionalString :: Bool -> String -> String
```

# Examples
:::{.example}
## `lib.strings.optionalString` usage example

```nix
optionalString true "some-string"
=> "some-string"
optionalString false "some-string"
=> ""
```

:::
