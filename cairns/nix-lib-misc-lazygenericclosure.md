+++
name = "nix-lib-misc-lazygenericclosure"
description = "lib.misc.lazyGenericClosure -- lazyGenericClosure lib.misc.lazyGenericClosure Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-lazygenericclosure", "lib-lazygenericclosure"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.lazyGenericClosure

source: https://noogle.dev/f/lib/misc/lazyGenericClosure/ (fetched 2026-12-08T03:41:14Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.lazyGenericClosure`

### lazyGenericClosure

## lib.misc.lazyGenericClosure

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.lazyGenericClosure

### Implementation

The following is the current implementation of this function.

```
{ startSet, operator }:
    let
      work =
        list: doneKeys: result:
        if list == [ ] then
          result
        else
          let
            x = head list;
            key = x.key;
          in
          if elem key doneKeys then
            work (tail list) doneKeys result
          else
            work (tail list ++ operator x) ([ key ] ++ doneKeys) ([ x ] ++ result);
    in
    work startSet [ ] [ ]

```
