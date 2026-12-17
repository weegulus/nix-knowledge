+++
name = "nix-pkgs-wrapclangmulti"
description = "pkgs.wrapClangMulti -- wrapClangMulti pkgs.wrapClangMulti Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-wrapclangmulti"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.wrapClangMulti

source: https://noogle.dev/f/pkgs/wrapClangMulti/ (fetched 2026-12-08T04:11:56Z, noogle's nixpkgs master, not the pin this reference was generated from)

### wrapClangMulti

## pkgs.wrapClangMulti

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
clang:
    callPackage ../development/compilers/llvm/multi.nix {
      inherit clang;
      gcc32 = pkgsi686Linux.gcc;
      gcc64 = pkgs.gcc;
    }

```
