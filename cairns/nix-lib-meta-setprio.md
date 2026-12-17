+++
name = "nix-lib-meta-setprio"
description = "lib.meta.setPrio -- Set the nix-env priority of the package."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-setprio", "lib-setprio"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.setPrio

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:208` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.setPrio`

noogle: https://noogle.dev/f/lib/meta/setPrio/

Set the nix-env priority of the package. Note that higher values are lower priority, and vice versa.

# Inputs

`priority`
: 1\. The priority to set.

`drv`
: 2\. Function argument

# Type

```
setPrio :: Int -> Derivation -> Derivation
```
