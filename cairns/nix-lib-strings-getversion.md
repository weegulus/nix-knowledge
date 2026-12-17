+++
name = "nix-lib-strings-getversion"
description = "lib.strings.getVersion -- This function takes an argument `x` that's either a derivation or a derivation's \"name\" attribute and extracts the version part from that argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-getversion", "lib-getversion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.getVersion

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2118` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getVersion`

noogle: https://noogle.dev/f/lib/strings/getVersion/

This function takes an argument `x` that's either a derivation or a
derivation's "name" attribute and extracts the version part from that
argument.

# Inputs

`x`
: 1\. Function argument

# Type

```
getVersion :: String | Derivation -> String
```

# Examples
:::{.example}
## `lib.strings.getVersion` usage example

```nix
getVersion "youtube-dl-2016.01.01"
=> "2016.01.01"
getVersion pkgs.youtube-dl
=> "2016.01.01"
```

:::
