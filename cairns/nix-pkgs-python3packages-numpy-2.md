+++
name = "nix-pkgs-python3packages-numpy-2"
description = "pkgs.python3Packages.numpy_2 -- numpy_2 pkgs.python3Packages.numpy_2 Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-numpy-2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.numpy_2

source: https://noogle.dev/f/pkgs/python3Packages/numpy_2/ (fetched 2026-12-08T04:07:40Z, noogle's nixpkgs master, not the pin this reference was generated from)

### numpy_2

## pkgs.python3Packages.numpy_2

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
v:
    if lib.isDerivation v then
      lib.warnOnInstantiate msg v
    else if lib.isAttrs v then
      lib.mapAttrs (_: lib.warn msg) v
    else if lib.isFunction v then
      arg: lib.warn msg (v arg)
    else if lib.isList v then
      map (lib.warn msg) v
    else
      # Can’t do better than this, and a `throw` would be more
      # disruptive for users…
      #
      # `nix search` flags up warnings already, so hopefully this won’t
      # make things much worse until we have proper CI for aliases,
      # especially since aliases of paths and numbers are presumably
      # not common.
      lib.warn msg v

```
