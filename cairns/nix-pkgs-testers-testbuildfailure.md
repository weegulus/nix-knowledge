+++
name = "nix-pkgs-testers-testbuildfailure"
description = "pkgs.testers.testBuildFailure -- or doc/build-helpers/testers.chapter.md Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-testbuildfailure"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.testBuildFailure

source: https://noogle.dev/f/pkgs/testers/testBuildFailure/ (fetched 2026-12-08T04:10:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

### testBuildFailure

## pkgs.testers.testBuildFailure

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or doc/build-helpers/testers.chapter.md

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
testBuildFailure =
    drv:
    drv.overrideAttrs (orig: {
      builder = buildPackages.bash;
      args = [
        (replaceVars ./expect-failure.sh {
          coreutils = buildPackages.coreutils;
          vars = lib.toShellVars {
            outputNames = (orig.outputs or [ "out" ]);
          };
        })
        orig.realBuilder or stdenv.shell
      ]
      ++ orig.args or [
        "-e"
        ../../stdenv/generic/source-stdenv.sh
        (orig.builder or ../../stdenv/generic/default-builder.sh)
      ];
    });

```
