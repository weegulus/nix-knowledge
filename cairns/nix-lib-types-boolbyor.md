+++
name = "nix-lib-types-boolbyor"
description = "lib.types.boolByOr -- A boolean, its values can be `true` or `false`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-boolbyor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.boolByOr

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:548` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

A boolean, its values can be `true` or `false`.
The result is `true` if _any_ of multiple definitions is `true`.
In other words, definitions are merged with the logical _OR_ operator.
