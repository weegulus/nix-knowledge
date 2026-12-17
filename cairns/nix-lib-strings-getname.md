+++
name = "nix-lib-strings-getname"
description = "lib.strings.getName -- This function takes an argument `x` that's either a derivation or a derivation's \"name\" attribute and extracts the name part from that argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-getname", "lib-getname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.getName

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2083` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getName`

noogle: https://noogle.dev/f/lib/strings/getName/

This function takes an argument `x` that's either a derivation or a
derivation's "name" attribute and extracts the name part from that
argument.

# Inputs

`x`
: 1\. Function argument

# Type

```
getName :: String | Derivation -> String
```

# Examples
:::{.example}
## `lib.strings.getName` usage example

```nix
getName "youtube-dl-2016.01.01"
=> "youtube-dl"
getName pkgs.youtube-dl
=> "youtube-dl"
```

:::
