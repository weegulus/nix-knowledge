+++
name = "nix-lib-misc-uniqlistext"
description = "lib.misc.uniqListExt -- uniqListExt lib.misc.uniqListExt Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-uniqlistext", "lib-uniqlistext"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.uniqListExt

source: https://noogle.dev/f/lib/misc/uniqListExt/ (fetched 2026-12-08T03:41:53Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.uniqListExt`

### uniqListExt

## lib.misc.uniqListExt

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.uniqListExt

### Implementation

The following is the current implementation of this function.

```
{
      inputList,
      outputList ? [ ],
      getter ? (x: x),
      compare ? (x: y: x == y),
    }:
    if inputList == [ ] then
      outputList
    else
      let
        x = head inputList;
        isX = y: (compare (getter y) (getter x));
        newOutputList = outputList ++ (if any isX outputList then [ ] else [ x ]);
      in
      uniqListExt {
        outputList = newOutputList;
        inputList = (tail inputList);
        inherit getter compare;
      }

```
