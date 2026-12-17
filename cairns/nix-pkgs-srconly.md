+++
name = "nix-pkgs-srconly"
description = "pkgs.srcOnly -- srcOnly pkgs.srcOnly Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-srconly"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.srcOnly

source: https://noogle.dev/f/pkgs/srcOnly/ (fetched 2026-12-08T04:09:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

### srcOnly

## pkgs.srcOnly

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
            __functor = self: result;
            __functionArgs = functionArgs result;
            override = overrideArgs;
          }

```
