+++
name = "nix-lib-misc-innerclosepropagation"
description = "lib.misc.innerClosePropagation -- innerClosePropagation lib.misc.innerClosePropagation Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-innerclosepropagation", "lib-innerclosepropagation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.innerClosePropagation

source: https://noogle.dev/f/lib/misc/innerClosePropagation/ (fetched 2026-12-08T03:41:11Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.innerClosePropagation`

### innerClosePropagation

## lib.misc.innerClosePropagation

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.innerClosePropagation

### Implementation

The following is the current implementation of this function.

```
acc: xs:
    if xs == [ ] then
      acc
    else
      let
        y = head xs;
        ys = tail xs;
      in
      if !isAttrs y then
        innerClosePropagation acc ys
      else
        let
          acc' = [ y ] ++ acc;
        in
        innerClosePropagation acc' (uniqList {
          inputList =
            (maybeAttrNullable "propagatedBuildInputs" [ ] y)
            ++ (maybeAttrNullable "propagatedNativeBuildInputs" [ ] y)
            ++ ys;
          acc = acc';
        })

```
