+++
name = "nix-pkgs-testers-nixostest"
description = "pkgs.testers.nixosTest -- nixosTest pkgs.testers.nixosTest Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-nixostest"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.nixosTest

source: https://noogle.dev/f/pkgs/testers/nixosTest/ (fetched 2026-12-08T04:09:55Z, noogle's nixpkgs master, not the pin this reference was generated from)

### nixosTest

## pkgs.testers.nixosTest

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
test:
    let
      loadedTest = if builtins.typeOf test == "path" then import test else test;
      calledTest = lib.toFunction loadedTest pkgs;
    in
    nixosTesting.simpleTest calledTest

```
