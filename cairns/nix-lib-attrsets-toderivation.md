+++
name = "nix-lib-attrsets-toderivation"
description = "lib.attrsets.toDerivation -- Converts a store path to a fake derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-toderivation", "lib-toderivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.toDerivation

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1431` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toDerivation`

noogle: https://noogle.dev/f/lib/attrsets/toDerivation/

Converts a store path to a fake derivation.

# Inputs

`path`

: A store path to convert to a derivation.

# Type

```
toDerivation :: Path -> Derivation
```
