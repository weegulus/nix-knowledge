+++
name = "nix-lib-types-serializablevaluewith"
description = "lib.types.serializableValueWith -- Creates a value type suitable for serialization formats."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-serializablevaluewith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.serializableValueWith

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:2424` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/serializableValueWith/

Creates a value type suitable for serialization formats.

Parameters:
- typeName: String describing the format (e.g. "JSON", "YAML", "XML")
- nullable: Whether the structured value type allows `null` values.

Returns a type suitable for structured data formats that supports:
- Basic types: boolean, integer, float, string, path
- Complex types: attribute sets and lists
