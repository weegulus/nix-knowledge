---
source: cairns/nix-pkgs-wraprustcwith.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-wraprustcwith]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.wrapRustcWith -- wrapRustcWith pkgs.wrapRustcWith Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!

# pkgs.wrapRustcWith

source: https://noogle.dev/f/pkgs/wrapRustcWith/ (fetched 2026-12-08T04:12:14Z, noogle's nixpkgs master, not the pin this reference was generated from)

### wrapRustcWith

## pkgs.wrapRustcWith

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
{ rustc-unwrapped, ... }@args: callPackage ../build-support/rust/rustc-wrapper args

```

## Related cairns

- [[nix-reference]]
