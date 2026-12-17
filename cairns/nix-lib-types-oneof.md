+++
name = "nix-lib-types-oneof"
description = "lib.types.oneOf -- <!-- SYNC WITH either ABOVE --> `types.oneOf` \\[ *`t1 t2`* ..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-oneof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.oneOf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2576` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/oneOf/

<!-- SYNC WITH either ABOVE -->

`types.oneOf` \[ *`t1 t2`* ... \]

Type *`t1`* or type *`t2`* and so forth, e.g.
`with types; oneOf [ int str bool ]`. Multiple definitions cannot be
merged.

::: {.warning}
`either` and `oneOf` eagerly decide the active type based on the passed types' shallow check method. For composite types like `attrsOf` and `submodule`, which both match all attribute set definitions, the first matching type in the list will be chosen for the returned option value, and this therefore also decides how nested values are checked and merged. For example, `oneOf [ (attrsOf int) (submodule {...}) ]` will always use `attrsOf int` for any attribute set value, even if it was intended as a submodule. This behavior is a trade-off that keeps the implementation simple and the evaluation order predictable, avoiding unexpected strictness problems such as infinite recursions. When proper type discrimination is needed, consider using a [sum type](#function-library-lib.types.attrTag) like `attrTag` instead.
:::
