+++
name = "nix-pkgs-wraprustc"
description = "pkgs.wrapRustc -- wrapRustc pkgs.wrapRustc Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-wraprustc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.wrapRustc

source: https://noogle.dev/f/pkgs/wrapRustc/ (fetched 2026-12-08T04:12:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

### wrapRustc

## pkgs.wrapRustc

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
rustc-unwrapped: wrapRustcWith { inherit rustc-unwrapped; }

```
