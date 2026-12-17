+++
name = "nix-lib-generators-toplist"
description = "lib.generators.toPlist -- Translate a simple Nix expression to Plist notation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-toplist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toPlist

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:656` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/toPlist/

Translate a simple Nix expression to [Plist notation](https://en.wikipedia.org/wiki/Property_list).

# Inputs

Structured function argument

: escape (optional, default: `false`)
  : If this option is true, XML special characters are escaped in string values and keys

Value
  : The value to be converted to Plist
