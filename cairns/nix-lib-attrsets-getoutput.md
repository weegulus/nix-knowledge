+++
name = "nix-lib-attrsets-getoutput"
description = "lib.attrsets.getOutput -- Get a package output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getoutput", "lib-getoutput"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getOutput

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1927` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getOutput`

noogle: https://noogle.dev/f/lib/attrsets/getOutput/

Get a package output.
If no output is found, fallback to `.out` and then to the default.
The function is idempotent: `getOutput "b" (getOutput "a" p) == getOutput "a" p`.

# Inputs

`output`

: 1\. Function argument

`pkg`

: 2\. Function argument

# Type

```
getOutput :: String -> :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getOutput` usage example

```nix
"${getOutput "dev" pkgs.openssl}"
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r-dev"
```

:::
