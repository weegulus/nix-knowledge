+++
name = "nix-lib-misc-foldargs"
description = "lib.misc.foldArgs -- foldArgs lib.misc.foldArgs Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-foldargs", "lib-foldargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.foldArgs

source: https://noogle.dev/f/lib/misc/foldArgs/ (fetched 2026-12-08T03:41:06Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.foldArgs`

### foldArgs

## lib.misc.foldArgs

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.foldArgs

### Implementation

The following is the current implementation of this function.

```
merger: f: init: x:
    let
      arg = (merger init (defaultMergeArg init x));
      # now add the function with composed args already applied to the final attrs
      base = (
        setAttrMerge "passthru" { } (f arg) (
          z:
          z
          // {
            function = foldArgs merger f arg;
            args = (attrByPath [ "passthru" "args" ] { } z) // x;
          }
        )
      );
      withStdOverrides = base // {
        override = base.passthru.function;
      };
    in
    withStdOverrides

```
