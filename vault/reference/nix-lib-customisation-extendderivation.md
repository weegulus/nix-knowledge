---
source: cairns/nix-lib-customisation-extendderivation.md
tags: [nix-ref-generated, nix-ref-lib, lib-customisation-extendderivation, lib-extendderivation]
type: reference
status: active
verified: 2026-12-08
---

> lib.customisation.extendDerivation -- Add attributes to each output of a derivation without changing the derivation itself and check a given condition when evaluating.

# lib.customisation.extendDerivation

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/customisation.nix:404` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.extendDerivation`

noogle: https://noogle.dev/f/lib/customisation/extendDerivation/

Add attributes to each output of a derivation without changing
the derivation itself and check a given condition when evaluating.

# Inputs

`condition`

: 1\. Function argument

`passthru`

: 2\. Function argument

`drv`

: 3\. Function argument

# Type

```
extendDerivation :: Bool -> Any -> Derivation -> Derivation
```

## Related cairns

- [[nix-reference]]
