+++
name = "nix-lib-types-attrlistwith"
description = "lib.types.attrListWith -- `types.attrListWith` { *`elemType`*, *`asAttrs`* ?"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-attrlistwith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.attrListWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1135` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/attrListWith/

`types.attrListWith` { *`elemType`*, *`asAttrs`* ? false, *`mergeAttrValues`* ? _name: values: values }

An ordered list of single-attribute attribute sets, where each value is of *`elemType`* type.

**Parameters**

`elemType` (Required)
: Specifies the type of each value in the attribute list.

`asAttrs`
: When `true`, the option value is an attribute set instead of a list.
  Duplicate keys are merged using `mergeAttrValues`.
  The ordered list is always available via `valueMeta.attrListValue`.

`mergeAttrValues`
: A function `name: values: mergedValue` that controls how duplicate keys
  are combined when `asAttrs = true`. This is passed as the callback to
  `lib.zipAttrsWith`. The `values` list is in order of priority.
  By default, all values are collected into a list.

**Behavior**

- `attrListWith { elemType = t; }` is equivalent to `attrListOf t`
