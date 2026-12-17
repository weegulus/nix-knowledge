+++
name = "nix-pkgs-makestaticlibraries"
description = "pkgs.makeStaticLibraries -- makeStaticLibraries pkgs.makeStaticLibraries Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makestaticlibraries"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeStaticLibraries

source: https://noogle.dev/f/pkgs/makeStaticLibraries/ (fetched 2026-12-08T04:06:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeStaticLibraries

## pkgs.makeStaticLibraries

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
stdenv:
    stdenv.override (old: {
      mkDerivationFromStdenv = extendMkDerivationArgs old extension;
    })

```
