+++
name = "nix-lib-trivial-booltostring"
description = "lib.trivial.boolToString -- Convert a boolean to a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-booltostring", "lib-booltostring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.boolToString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:288` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.boolToString`

noogle: https://noogle.dev/f/lib/trivial/boolToString/

Convert a boolean to a string.

This function uses the strings "true" and "false" to represent
boolean values. Calling `toString` on a bool instead returns "1"
and "" (sic!).

# Inputs

`b`

: 1\. Function argument

# Type

```
boolToString :: Bool -> String
```
