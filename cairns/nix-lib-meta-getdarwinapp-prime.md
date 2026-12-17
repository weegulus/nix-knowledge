+++
name = "nix-lib-meta-getdarwinapp-prime"
description = "lib.meta.getDarwinApp' -- Get the path of an darwin app for a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-getdarwinapp-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.getDarwinApp'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:652` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/meta/getDarwinApp'/

Get the path of an darwin app for a derivation.

# Inputs

`x`

: 1\. Function argument

`y`

: 2\. Function argument

# Type

```
getDarwinApp' :: Derivation -> String -> StorePath
```

# Examples
:::{.example}
## `lib.meta.getDarwinApp'` usage example

```nix
getDarwinApp' pkgs.linear "Linear.app"
=> "/nix/store/z4vh6ldb2vpspv307q7mk6wazfmh5dic-linear-1.30.2/Applications/Linear.app"
getDarwinApp' pkgs.vscodium "VSCodium.app"
=> "/nix/store/0y95mgmlrs8cayv2cnj23xjfljwhlib0-vscodium-1.121.03429/Applications/VSCodium.app"
```

:::
