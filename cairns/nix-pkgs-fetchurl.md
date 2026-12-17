+++
name = "nix-pkgs-fetchurl"
description = "pkgs.fetchurl -- fetchurl pkgs.fetchurl Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchurl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchurl

source: https://noogle.dev/f/pkgs/fetchurl/ (fetched 2026-12-08T04:03:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchurl

## pkgs.fetchurl

Functor

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Nix manual

Download the specified URL and return the path of the downloaded file. `arg` can be either a string denoting the URL, or an attribute set with the following attributes:

-

`url`

The URL of the file to download.

-

`name` (default: the last path component of the URL)

A name for the file in the store. This can be useful if the URL has any characters that are invalid for the store.

Not available in restricted evaluation mode.

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
fpargs:
        transformDrv (
          constructDrv (
            final:
            let
              previous = if isFunction fpargs then fpargs final else fpargs;
            in
            removeAttrs previous excludeDrvArgNames // extendDrvArgs final previous
          )
        )

```
