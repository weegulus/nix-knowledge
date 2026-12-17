+++
name = "nix-pkgs-buildmozillamach"
description = "pkgs.buildMozillaMach -- buildMozillaMach pkgs.buildMozillaMach Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-buildmozillamach"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.buildMozillaMach

source: https://noogle.dev/f/pkgs/buildMozillaMach/ (fetched 2026-12-08T03:58:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildMozillaMach

## pkgs.buildMozillaMach

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
opts: callPackage (import ../build-support/build-mozilla-mach/default.nix opts) { }

```
