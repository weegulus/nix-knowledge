+++
name = "nix-lib-attrsets-getlib"
description = "lib.attrsets.getLib -- Get a package's `lib` output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getlib", "lib-getlib"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getLib

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2026` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getLib`

noogle: https://noogle.dev/f/lib/attrsets/getLib/

Get a package's `lib` output.
If the output does not exist, fallback to `.out` and then to the default.

# Inputs

`pkg`

: The package whose `lib` output will be retrieved.

# Type

```
getLib :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getLib` usage example

```nix
"${getLib pkgs.openssl}"
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r-lib"
```

:::
