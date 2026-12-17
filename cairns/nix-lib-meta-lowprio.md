+++
name = "nix-lib-meta-lowprio"
description = "lib.meta.lowPrio -- Decrease the nix-env priority of the package, i.e., other versions/variants of the package will be preferred."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-lowprio", "lib-lowprio"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.lowPrio

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:226` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.lowPrio`

noogle: https://noogle.dev/f/lib/meta/lowPrio/

Decrease the nix-env priority of the package, i.e., other
versions/variants of the package will be preferred.

# Inputs

`drv`

: 1\. Function argument

# Type

```
lowPrio :: Derivation -> Derivation
```
