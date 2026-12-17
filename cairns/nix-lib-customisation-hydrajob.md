+++
name = "nix-lib-customisation-hydrajob"
description = "lib.customisation.hydraJob -- Strip a derivation of all non-essential attributes, returning only those needed by hydra-eval-jobs."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-customisation-hydrajob", "lib-hydrajob"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.customisation.hydraJob

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:468` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.hydraJob`

noogle: https://noogle.dev/f/lib/customisation/hydraJob/

Strip a derivation of all non-essential attributes, returning
only those needed by hydra-eval-jobs. Also strictly evaluate the
result to ensure that there are no thunks kept alive to prevent
garbage collection.

# Inputs

`drv`

: 1\. Function argument

# Type

```
hydraJob :: (Derivation | Null) -> (Derivation | Null)
```
