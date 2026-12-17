+++
name = "nix-lib-misc-checkreqs"
description = "lib.misc.checkReqs -- Output : are reqs satisfied?"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-checkreqs", "lib-checkreqs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.checkReqs

source: https://noogle.dev/f/lib/misc/checkReqs/ (fetched 2026-12-08T03:40:57Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.checkReqs`

### checkReqs

## lib.misc.checkReqs

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

Output : are reqs satisfied? It's asserted.

##### Noogle detected

### Aliases

- lib.checkReqs

### Implementation

The following is the current implementation of this function.

```
checkReqs =
    attrSet: argList: condList:
    (foldr and true (
      map (
        x:
        let
          name = (head x);
        in

        (
          (checkFlag attrSet name)
          -> (foldr and true (
            map (
              y:
              let
                val = (getValue attrSet argList y);
              in
              (val != null) && (val != false)
            ) (tail x)
          ))
        )
      ) condList
    ));

```
