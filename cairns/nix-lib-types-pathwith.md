+++
name = "nix-lib-types-pathwith"
description = "lib.types.pathWith -- `types.pathWith` { *`inStore`* ?"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-pathwith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.pathWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:969` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/pathWith/

`types.pathWith` { *`inStore`* ? `null`, *`absolute`* ? `null` }

A filesystem path. Either a string or something that can be coerced
to a string.

**Parameters**

`inStore` (`Boolean` or `null`, default `null`)
: Whether the path must be in the store (`true`), must not be in the store
  (`false`), or it doesn't matter (`null`)

`absolute` (`Boolean` or `null`, default `null`)
: Whether the path must be absolute (`true`), must not be absolute
  (`false`), or it doesn't matter (`null`)

**Behavior**
- `pathWith { inStore = true; }` is equivalent to `pathInStore`
- `pathWith { absolute = true; }` is equivalent to `path`
- `pathWith { inStore = false; absolute = true; }` requires an absolute
  path that is not in the store. Useful for password files that shouldn't be
  leaked into the store.
