+++
name = "nix-lib-types-attrlistof"
description = "lib.types.attrListOf -- `types.attrListOf` *`t`* An ordered list of single-attribute attribute sets, where each value is of *`t`* type."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-attrlistof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.attrListOf

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1108` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/attrListOf/

`types.attrListOf` *`t`*

An ordered list of single-attribute attribute sets, where each value is of *`t`* type.
The output is always `[ { name1 = value1; } { name2 = value2; } ... ]`.

Definitions can be provided in two formats, which may be mixed via `lib.mkMerge`, `imports`, etc:

- **List format**: `[ { a = 1; } { b = 2; } ]` — each element must be a single-attribute attribute set.
  Elements may be wrapped in `lib.mkOrder` (or `lib.mkBefore`/`lib.mkAfter`) to control ordering;
  unwrapped elements use the default order priority.

- **Attribute set format**: `{ a = lib.mkOrder 100 1; b = 2; }` — each name-value pair becomes a single-attribute attribute set in the output.
  Values may be wrapped in `lib.mkOrder` (or `lib.mkBefore`/`lib.mkAfter`) to control ordering.
  Values without `lib.mkOrder` use the default priority.

Multiple definitions of the same option are concatenated and then sorted by priority.
Entries at the same priority level preserve their definition order.
