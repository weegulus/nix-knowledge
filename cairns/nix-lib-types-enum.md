+++
name = "nix-lib-types-enum"
description = "lib.types.enum -- `types.enum` *`l`* One element of the list *`l`*, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-enum"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.enum

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2375` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/enum/

`types.enum` *`l`*

One element of the list *`l`*, e.g. `types.enum [ "left" "right" ]`.
Multiple definitions cannot be merged.

If you want to pair these values with more information, possibly of
distinct types, consider using a [sum type](#function-library-lib.types.attrTag).
