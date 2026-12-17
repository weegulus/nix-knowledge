+++
name = "nix-pkgs-testers-runnixostest"
description = "pkgs.testers.runNixOSTest -- runNixOSTest pkgs.testers.runNixOSTest Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-runnixostest"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.runNixOSTest

source: https://noogle.dev/f/pkgs/testers/runNixOSTest/ (fetched 2026-12-08T04:10:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### runNixOSTest

## pkgs.testers.runNixOSTest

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
testModule:
    nixos.runTest {
      _file = "pkgs.runNixOSTest implementation";
      imports = [
        (lib.setDefaultModuleLocation "the argument that was passed to pkgs.runNixOSTest" testModule)
      ];
      hostPkgs = pkgs;
      node.pkgs = pkgsLinux;
    }

```
