+++
name = "nix-lib-attrsets-getbin"
description = "lib.attrsets.getBin -- Get a package's `bin` output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getbin", "lib-getbin"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getBin

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1997` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getBin`

noogle: https://noogle.dev/f/lib/attrsets/getBin/

Get a package's `bin` output.
If the output does not exist, fallback to `.out` and then to the default.

# Inputs

`pkg`

: The package whose `bin` output will be retrieved.

# Type

```
getBin :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getBin` usage example

```nix
"${getBin pkgs.openssl}"
=> "/nix/store/00000000000000000000000000000000-openssl-1.0.1r"
```

:::
