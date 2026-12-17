+++
name = "nix-lib-attrsets-choosedevoutputs"
description = "lib.attrsets.chooseDevOutputs -- Pick the outputs of packages to place in `buildInputs` Inputs `pkgs` : List of packages."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-choosedevoutputs", "lib-choosedevoutputs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.chooseDevOutputs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2167` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.chooseDevOutputs`

noogle: https://noogle.dev/f/lib/attrsets/chooseDevOutputs/

Pick the outputs of packages to place in `buildInputs`

# Inputs

`pkgs`

: List of packages.

# Type

```
chooseDevOutputs :: [Derivation] -> [Derivation]
```
