+++
name = "nix-lib-strings-removeprefix"
description = "lib.strings.removePrefix -- Returns a string without the specified prefix, if the prefix matches."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-removeprefix", "lib-removeprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.removePrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1919` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.removePrefix`

noogle: https://noogle.dev/f/lib/strings/removePrefix/

Returns a string without the specified prefix, if the prefix matches.

# Inputs

`prefix`
: Prefix to remove if it matches

`str`
: Input string

# Type

```
removePrefix :: String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.removePrefix` usage example

```nix
removePrefix "foo." "foo.bar.baz"
=> "bar.baz"
removePrefix "xxx" "foo.bar.baz"
=> "foo.bar.baz"
```

:::
