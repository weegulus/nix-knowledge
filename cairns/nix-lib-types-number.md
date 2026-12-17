+++
name = "nix-lib-types-number"
description = "lib.types.number -- Either a signed integer or a floating point number."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-number"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.number

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:693` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

Either a signed integer or a floating point number. No implicit conversion
is done between the two types, and multiple equal definitions will only be
merged if they have the same type.
