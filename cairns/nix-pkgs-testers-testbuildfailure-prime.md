+++
name = "nix-pkgs-testers-testbuildfailure-prime"
description = "pkgs.testers.testBuildFailure' -- testBuildFailure' pkgs.testers.testBuildFailure' Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-testbuildfailure-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.testBuildFailure'

source: https://noogle.dev/f/pkgs/testers/testBuildFailure'/ (fetched 2026-12-08T04:10:09Z, noogle's nixpkgs master, not the pin this reference was generated from)

### testBuildFailure'

## pkgs.testers.testBuildFailure'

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
    drv,
    name ? "testBuildFailure-${drv.name}",
    expectedBuilderExitCode ? 1,
    expectedBuilderLogEntries ? [ ],
    script ? "",
  }:
  stdenvNoCC.mkDerivation (finalAttrs: {
    __structuredAttrs = true;
    strictDeps = true;

    inherit name;

    nativeBuildInputs = [ finalAttrs.failed ];

    failed = testers.testBuildFailure drv;

    inherit expectedBuilderExitCode expectedBuilderLogEntries;

    inherit script;

    buildCommandPath = ./build-command.sh;

    meta = {
      description = "Wrapper around testers.testBuildFailure to simplify common use cases";
      maintainers = [ lib.maintainers.connorbaker ];
    };
  })

```
