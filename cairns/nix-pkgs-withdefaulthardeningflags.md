+++
name = "nix-pkgs-withdefaulthardeningflags"
description = "pkgs.withDefaultHardeningFlags -- withDefaultHardeningFlags pkgs.withDefaultHardeningFlags Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-withdefaulthardeningflags"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.withDefaultHardeningFlags

source: https://noogle.dev/f/pkgs/withDefaultHardeningFlags/ (fetched 2026-12-08T04:11:49Z, noogle's nixpkgs master, not the pin this reference was generated from)

### withDefaultHardeningFlags

## pkgs.withDefaultHardeningFlags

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
defaultHardeningFlags: stdenv:
    let
      bintools =
        let
          bintools' = stdenv.cc.bintools;
        in
        if bintools' ? override then
          (bintools'.override {
            inherit defaultHardeningFlags;
          })
        else
          bintools';
    in
    stdenv.override (old: {
      cc =
        if stdenv.cc == null then
          null
        else
          stdenv.cc.override {
            inherit bintools;
          };
      allowedRequisites = lib.mapNullable (rs: rs ++ [ bintools ]) (stdenv.allowedRequisites or null);
    })

```
