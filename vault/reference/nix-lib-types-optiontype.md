---
source: cairns/nix-lib-types-optiontype.md
tags: [nix-ref-generated, nix-ref-lib, lib-types-optiontype]
type: reference
status: active
verified: 2026-12-08
---

> lib.types.optionType -- The type of an option's type.

# lib.types.optionType

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2109` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

The type of an option's type. Its merging operation ensures that nested
options have the correct file location annotated, and that if possible,
multiple option definitions are correctly merged together. The main use
case is as the type of the `_module.freeformType` option.

## Related cairns

- [[nix-reference]]
