+++
name = "nix-lib-options-isoption"
description = "lib.options.isOption -- Returns true when the given argument `a` is an option Inputs `a` : Any value to check whether it is an option Examples :::{.example} `lib.options.isOption` usage example"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-isoption", "lib-isoption"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.isOption

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:78` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.isOption`

noogle: https://noogle.dev/f/lib/options/isOption/

Returns true when the given argument `a` is an option

# Inputs

`a`
: Any value to check whether it is an option

# Examples
:::{.example}
## `lib.options.isOption` usage example

```nix
isOption 1             // => false
isOption (mkOption {}) // => true
```

:::

# Type

```
isOption :: Any -> Bool
```
