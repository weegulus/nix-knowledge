+++
name = "nix-pkgs-fetchdebianpatch"
description = "pkgs.fetchDebianPatch -- fetchDebianPatch pkgs.fetchDebianPatch Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchdebianpatch"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchDebianPatch

source: https://noogle.dev/f/pkgs/fetchDebianPatch/ (fetched 2026-12-08T04:02:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchDebianPatch

## pkgs.fetchDebianPatch

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
    pname,
    version,
    debianRevision ? null,
    area ? "main",
    patch,
    name ? patch,
    hash,
  }:
  let
    inherit (lib.strings) hasPrefix substring;
    prefix = substring 0 (if hasPrefix "lib" pname then 4 else 1) pname;
    versionString = if debianRevision == null then version else "${version}-${debianRevision}";
  in
  fetchpatch {
    inherit name hash;
    url =
      "https://sources.debian.org/data/${area}/${prefix}/"
      + "${pname}/${versionString}/debian/patches/${patch}";
  }

```
