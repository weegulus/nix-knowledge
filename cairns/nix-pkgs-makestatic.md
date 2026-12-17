+++
name = "nix-pkgs-makestatic"
description = "pkgs.makeStatic -- Puts all the other ones together Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makestatic"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeStatic

source: https://noogle.dev/f/pkgs/makeStatic/ (fetched 2026-12-08T04:06:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeStatic

## pkgs.makeStatic

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Puts all the other ones together

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeStatic =
    stdenv:
    lib.foldl' (lib.flip lib.id) stdenv (
      lib.optional stdenv.hostPlatform.isDarwin makeStaticDarwin

      ++ [
        makeStaticLibraries
        propagateBuildInputs
      ]

      # Apple does not provide a static version of libSystem or crt0.o
      # So we can’t build static binaries without extensive hacks.
      ++ lib.optional (!stdenv.hostPlatform.isDarwin) makeStaticBinaries
    );

```
