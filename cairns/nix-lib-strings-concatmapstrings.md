+++
name = "nix-lib-strings-concatmapstrings"
description = "lib.strings.concatMapStrings -- Map a function over a list and concatenate the resulting strings."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-concatmapstrings", "lib-concatmapstrings"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.concatMapStrings

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:146` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.concatMapStrings`

noogle: https://noogle.dev/f/lib/strings/concatMapStrings/

Map a function over a list and concatenate the resulting strings.

# Inputs

`f`
: 1\. Function argument

`list`
: 2\. Function argument

# Type

```
concatMapStrings :: (a -> String) -> [a] -> String
```

# Examples
:::{.example}
## `lib.strings.concatMapStrings` usage example

```nix
concatMapStrings (x: "a" + x) ["foo" "bar"]
=> "afooabar"
```

:::
