+++
name = "nix-pkgs-stdenv-overrides"
description = "pkgs.stdenv.overrides -- overrides pkgs.stdenv.overrides Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-stdenv-overrides"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.stdenv.overrides

source: https://noogle.dev/f/pkgs/stdenv/overrides/ (fetched 2026-12-08T04:09:38Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrides

## pkgs.stdenv.overrides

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
self: super:
          {
            inherit (prevStage)
              gzip
              bzip2
              xz
              bashNonInteractive
              coreutils
              findutils
              gawk
              gnused
              gnugrep
              gnupatch
              patchelf
              attr
              acl
              zlib
              libunistring
              ;
            inherit (prevStage.gnugrep) pcre2;
            ${localSystem.libc} = prevStage.${localSystem.libc};

            # Hack: avoid libidn2.{bin,dev} referencing bootstrap tools.  There's a logical cycle.
            libidn2 = import ../../development/libraries/libidn2/no-bootstrap-reference.nix {
              inherit lib;
              inherit (prevStage) libidn2;
              inherit (self)
                stdenv
                runCommandLocal
                libunistring
                ;
            };
          }
          // lib.optionalAttrs (super.stdenv.targetPlatform == localSystem) {
            # Need to get rid of these when cross-compiling.
            inherit (prevStage) binutils binutils-unwrapped;
            gcc = cc;
          }

```
