+++
name = "nix-lib-attrsets-getdev"
description = "lib.attrsets.getDev -- Get a package's `dev` output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getdev", "lib-getdev"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getDev

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2088` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getDev`

noogle: https://noogle.dev/f/lib/attrsets/getDev/

Get a package's `dev` output.
If the output does not exist, fallback to `.out` and then to the default.

# Inputs

`pkg`

: The package whose `dev` output will be retrieved.

# Type

```
getDev :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getDev` usage example

```nix
"${getDev pkgs.openssl}"
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r-dev"
```

:::
