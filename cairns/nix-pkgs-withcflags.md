+++
name = "nix-pkgs-withcflags"
description = "pkgs.withCFlags -- Modify a stdenv so that it builds binaries with the specified list of compilerFlags appended and passed to the compiler."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-withcflags"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.withCFlags

source: https://noogle.dev/f/pkgs/withCFlags/ (fetched 2026-12-08T04:11:48Z, noogle's nixpkgs master, not the pin this reference was generated from)

### withCFlags

## pkgs.withCFlags

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Modify a stdenv so that it builds binaries with the specified list of compilerFlags appended and passed to the compiler.

This example builds a single package with -funroll-loops and -O3 passed to each compiler invocation.

Example: hello.override { stdenv = stdenvAdapters.withCFlags [ "-funroll-loops" "-O3" ] stdenv; }

To rebuild every package with the flags, use `config.replaceStdenv` rather than overriding `stdenv` in an overlay. Overlays also apply to the stdenv bootstrap stages, so the flags would reach the bootstrap compilers, which may not support them (for example, -flto).

Example (Nixpkgs config, e.g. `nixpkgs.config` on NixOS): replaceStdenv = { pkgs }: pkgs.stdenvAdapters.withCFlags [ "-funroll-loops" "-O3" ] pkgs.stdenv;

Cross package sets (pkgsCross, pkgsStatic, ...) ignore `config.replaceStdenv`; use `config.replaceCrossStdenv` for those.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
withCFlags =
    compilerFlags:
    overrideMkDerivationArgs (args: {
      env = (args.env or { }) // {
        NIX_CFLAGS_COMPILE = toString (args.env.NIX_CFLAGS_COMPILE or "") + " ${toString compilerFlags}";
      };
    });

```
