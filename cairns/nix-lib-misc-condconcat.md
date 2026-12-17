+++
name = "nix-lib-misc-condconcat"
description = "lib.misc.condConcat -- condConcat lib.misc.condConcat Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-condconcat", "lib-condconcat"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.condConcat

source: https://noogle.dev/f/lib/misc/condConcat/ (fetched 2026-12-08T03:41:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.condConcat`

### condConcat

## lib.misc.condConcat

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.condConcat

### Implementation

The following is the current implementation of this function.

```
name: list: checker:
    if list == [ ] then
      name
    else if checker (head list) then
      condConcat (name + (head (tail list))) (tail (tail list)) checker
    else
      condConcat name (tail (tail list)) checker

```
