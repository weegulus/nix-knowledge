+++
name = "nix-lib-types-either"
description = "lib.types.either -- <!-- SYNC WITH oneOf BELOW --> `types.either` *`t1 t2`* Type *`t1`* or type *`t2`*, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-either"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.either

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2476` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/either/

<!-- SYNC WITH oneOf BELOW -->

`types.either` *`t1 t2`*

Type *`t1`* or type *`t2`*, e.g. `with types; either int str`.
Multiple definitions cannot be merged.

::: {.warning}
`either` and `oneOf` eagerly decide the active type based on the passed types' shallow check method. For composite types like `attrsOf` and `submodule`, which both match all attribute set definitions, the first type argument will be chosen for the returned option value, and this therefore also decides how nested values are checked and merged. For example, `either (attrsOf int) (submodule {...})` will always use `attrsOf int` for any attribute set value, even if it was intended as a submodule. This behavior is a trade-off that keeps the implementation simple and the evaluation order predictable, avoiding unexpected strictness problems such as infinite recursions. When proper type discrimination is needed, consider using a [sum type](#function-library-lib.types.attrTag) like `attrTag` instead.
:::
