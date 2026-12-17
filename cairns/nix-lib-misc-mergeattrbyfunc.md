+++
name = "nix-lib-misc-mergeattrbyfunc"
description = "lib.misc.mergeAttrByFunc -- foldArgs, composedArgsAndFun or applyAndFun."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-mergeattrbyfunc", "lib-mergeattrbyfunc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.mergeAttrByFunc

source: https://noogle.dev/f/lib/misc/mergeAttrByFunc/ (fetched 2026-12-08T03:41:36Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeAttrByFunc`

### mergeAttrByFunc

## lib.misc.mergeAttrByFunc

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

foldArgs, composedArgsAndFun or applyAndFun. Example: composableDerivation in all-packages.nix

##### Noogle detected

### Aliases

- lib.mergeAttrByFunc

### Implementation

The following is the current implementation of this function.

```
mergeAttrByFunc =
    x: y:
    let
      mergeAttrBy2 = {
        mergeAttrBy = mergeAttrs;
      }
      // (maybeAttr "mergeAttrBy" { } x)
      // (maybeAttr "mergeAttrBy" { } y);
    in
    foldr mergeAttrs { } [
      x
      y
      (mapAttrs
        (
          a: v: # merge special names using given functions
          if x ? ${a} then
            if y ? ${a} then
              v x.${a} y.${a} # both have attr, use merge func
            else
              x.${a} # only x has attr
          else
            y.${a} # only y has attr)
        )
        (
          removeAttrs mergeAttrBy2
            # don't merge attrs which are neither in x nor y
            (filter (a: !x ? ${a} && !y ? ${a}) (attrNames mergeAttrBy2))
        )
      )
    ];

```
