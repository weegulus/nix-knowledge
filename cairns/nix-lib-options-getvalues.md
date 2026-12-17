+++
name = "nix-lib-options-getvalues"
description = "lib.options.getValues -- Extracts values of all `value` keys of the given list."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-getvalues", "lib-getvalues"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.getValues

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:543` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getValues`

noogle: https://noogle.dev/f/lib/options/getValues/

Extracts values of all `value` keys of the given list.

# Type

```
getValues :: [{ value :: a; ... }] -> [a]
```

# Examples
:::{.example}
## `getValues` usage example

```nix
getValues [ { value = 1; } { value = 2; } ] // => [ 1 2 ]
getValues [ ]                               // => [ ]
```

:::
