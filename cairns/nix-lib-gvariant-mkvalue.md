+++
name = "nix-lib-gvariant-mkvalue"
description = "lib.gvariant.mkValue -- Returns the GVariant value that most closely matches the given Nix value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-gvariant-mkvalue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.gvariant.mkValue

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/gvariant.nix:135` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/gvariant/mkValue/

Returns the GVariant value that most closely matches the given Nix value.
If no GVariant value can be found unambiguously then error is thrown.

# Inputs

`v`

: 1\. Function argument

# Type

```
mkValue :: Any -> GVariant
```
