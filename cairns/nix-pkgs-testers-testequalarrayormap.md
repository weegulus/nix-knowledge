+++
name = "nix-pkgs-testers-testequalarrayormap"
description = "pkgs.testers.testEqualArrayOrMap -- testEqualArrayOrMap pkgs.testers.testEqualArrayOrMap Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-testequalarrayormap"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.testEqualArrayOrMap

source: https://noogle.dev/f/pkgs/testers/testEqualArrayOrMap/ (fetched 2026-12-08T04:10:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

### testEqualArrayOrMap

## pkgs.testers.testEqualArrayOrMap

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
    name,
    valuesArray ? null,
    valuesMap ? null,
    expectedArray ? null,
    expectedMap ? null,
    script,
  }:
  assert lib.assertMsg (
    expectedArray != null || expectedMap != null
  ) "testEqualArrayOrMap: at least one of 'expectedArray' or 'expectedMap' must be provided";
  stdenvNoCC.mkDerivation {
    __structuredAttrs = true;
    strictDeps = true;

    inherit name;

    nativeBuildInputs = [
      arrayUtilities.isDeclaredArray
      ./assert-equal-array.sh
      arrayUtilities.isDeclaredMap
      arrayUtilities.getSortedMapKeys
      ./assert-equal-map.sh
    ];

    inherit valuesArray valuesMap;
    inherit expectedArray expectedMap;

    inherit script;

    buildCommandPath = ./build-command.sh;
  }

```
