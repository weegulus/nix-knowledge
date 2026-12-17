+++
name = "nix-lib-meta-getdarwinapp"
description = "lib.meta.getDarwinApp -- Get the path to the main darwin app of a package based on `meta.mainDarwinApp` Inputs `x` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-getdarwinapp", "lib-getdarwinapp"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.getDarwinApp

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:612` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getDarwinApp`

noogle: https://noogle.dev/f/lib/meta/getDarwinApp/

Get the path to the main darwin app of a package based on `meta.mainDarwinApp`

# Inputs

`x`

: 1\. Function argument

# Type

```
getDarwinApp :: Derivation -> StorePath
```

# Examples
:::{.example}
## `lib.meta.getDarwinApp` usage example

```nix
getDarwinApp pkgs.vscodium
=> "/nix/store/0y95mgmlrs8cayv2cnj23xjfljwhlib0-vscodium-1.121.03429/Applications/VSCodium.app"
getDarwinApp pkgs.slack
=> "/nix/store/g52cl8dblki8dr5bkr0vajpkralkmhi0-slack-4.49.89/Applications/Slack.app"
```

:::
