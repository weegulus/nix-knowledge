+++
name = "nix-lib-attrsets-getman"
description = "lib.attrsets.getMan -- Get a package's `man` output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getman", "lib-getman"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getMan

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2150` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getMan`

noogle: https://noogle.dev/f/lib/attrsets/getMan/

Get a package's `man` output.
If the output does not exist, fallback to `.out` and then to the default.

# Inputs

`pkg`

: The package whose `man` output will be retrieved.

# Type

```
getMan :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getMan` usage example

```nix
"${getMan pkgs.openssl}"
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r-man"
```

:::
