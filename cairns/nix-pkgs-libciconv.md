+++
name = "nix-pkgs-libciconv"
description = "pkgs.libcIconv -- libcIconv pkgs.libcIconv Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-libciconv"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.libcIconv

source: https://noogle.dev/f/pkgs/libcIconv/ (fetched 2026-12-08T04:05:53Z, noogle's nixpkgs master, not the pin this reference was generated from)

### libcIconv

## pkgs.libcIconv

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
libc:
    let
      inherit (libc) pname version;
      libcDev = lib.getDev libc;
    in
    runCommand "${pname}-iconv-${version}"
      {
        strictDeps = true;
        __structuredAttrs = true;
      }
      ''
        mkdir -p $out/include
        ln -sv ${libcDev}/include/iconv.h $out/include
      ''

```
