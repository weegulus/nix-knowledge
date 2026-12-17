+++
name = "nix-lib-misc-closepropagationfast"
description = "lib.misc.closePropagationFast -- See https://github.com/NixOS/nixpkgs/pull/194391 for details."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-closepropagationfast", "lib-closepropagation", "lib-misc-closepropagation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.closePropagationFast

source: https://noogle.dev/f/lib/misc/closePropagationFast/ (fetched 2026-12-08T03:40:59Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.closePropagation`, `lib.misc.closePropagation`

### closePropagationFast

## lib.misc.closePropagationFast

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

See https://github.com/NixOS/nixpkgs/pull/194391 for details.

##### Noogle detected

### Aliases

- lib.closePropagation
- lib.misc.closePropagation

### Implementation

The following is the current implementation of this function.

```
closePropagationFast =
    list:
    builtins.catAttrs "val" (
      builtins.genericClosure {
        startSet = map (x: {
          key = x.outPath;
          val = x;
        }) (builtins.filter (x: x != null) list);
        operator =
          item:
          if !builtins.isAttrs item.val then
            [ ]
          else
            builtins.concatMap (
              x:
              if x != null then
                [
                  {
                    key = x.outPath;
                    val = x;
                  }
                ]
              else
                [ ]
            ) ((item.val.propagatedBuildInputs or [ ]) ++ (item.val.propagatedNativeBuildInputs or [ ]));
      }
    );

```
