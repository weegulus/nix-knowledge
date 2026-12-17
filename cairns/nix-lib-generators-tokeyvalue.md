+++
name = "nix-lib-generators-tokeyvalue"
description = "lib.generators.toKeyValue -- Generate a key-value-style config file from an attrset."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-tokeyvalue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toKeyValue

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:191` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/toKeyValue/

Generate a key-value-style config file from an attrset.

# Inputs

Structured function argument

: mkKeyValue (optional, default: `mkKeyValueDefault {} "="`)
  : format a setting line from key and value

: listsAsDuplicateKeys (optional, default: `false`)
  : allow lists as values for duplicate keys

: indent (optional, default: `""`)
  : Initial indentation level
