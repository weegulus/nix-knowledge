+++
name = "nix-lib-misc-nixtype"
description = "lib.misc.nixType -- nixType lib.misc.nixType Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-nixtype", "lib-nixtype"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.nixType

source: https://noogle.dev/f/lib/misc/nixType/ (fetched 2026-12-08T03:41:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.nixType`

### nixType

## lib.misc.nixType

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.nixType

### Implementation

The following is the current implementation of this function.

```
x:
    if isAttrs x then
      if x ? outPath then "derivation" else "attrs"
    else if isFunction x then
      "function"
    else if isList x then
      "list"
    else if x == true then
      "bool"
    else if x == false then
      "bool"
    else if x == null then
      "null"
    else if isInt x then
      "int"
    else
      "string"

```
