+++
name = "nix-pkgs-testers-haspkgconfigmodule"
description = "pkgs.testers.hasPkgConfigModule -- hasPkgConfigModule pkgs.testers.hasPkgConfigModule Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-haspkgconfigmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.hasPkgConfigModule

source: https://noogle.dev/f/pkgs/testers/hasPkgConfigModule/ (fetched 2026-12-08T04:09:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

### hasPkgConfigModule

## pkgs.testers.hasPkgConfigModule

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
{ moduleName, ... }@args:
    lib.warn
      "testers.hasPkgConfigModule has been deprecated in favor of testers.hasPkgConfigModules. It accepts a list of strings via the moduleNames argument instead of a single moduleName."
      (
        testers.hasPkgConfigModules (
          removeAttrs args [ "moduleName" ]
          // {
            moduleNames = [ moduleName ];
          }
        )
      )

```
