+++
name = "nix-pkgs-buildrustcrate"
description = "pkgs.buildRustCrate -- buildRustCrate pkgs.buildRustCrate Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-buildrustcrate"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.buildRustCrate

source: https://noogle.dev/f/pkgs/buildRustCrate/ (fetched 2026-12-08T03:58:39Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildRustCrate

## pkgs.buildRustCrate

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
