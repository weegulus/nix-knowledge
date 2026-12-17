+++
name = "nix-lib-misc-uniqlist"
description = "lib.misc.uniqList -- This function has O(n^2) performance."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-uniqlist", "lib-uniqlist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.uniqList

source: https://noogle.dev/f/lib/misc/uniqList/ (fetched 2026-12-08T03:41:52Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.uniqList`

### uniqList

## lib.misc.uniqList

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

This function has O(n^2) performance.

##### Noogle detected

### Aliases

- lib.uniqList

### Implementation

The following is the current implementation of this function.

```
uniqList =
    {
      inputList,
      acc ? [ ],
    }:
    let
      go =
        xs: acc:
        if xs == [ ] then
          [ ]
        else
          let
            x = head xs;
            y = if elem x acc then [ ] else [ x ];
          in
          y ++ go (tail xs) (y ++ acc);
    in
    go inputList acc;

```
