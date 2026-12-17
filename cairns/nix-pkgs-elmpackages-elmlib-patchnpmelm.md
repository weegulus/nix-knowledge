+++
name = "nix-pkgs-elmpackages-elmlib-patchnpmelm"
description = "pkgs.elmPackages.elmLib.patchNpmElm -- patchNpmElm pkgs.elmPackages.elmLib.patchNpmElm Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-elmpackages-elmlib-patchnpmelm"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.elmPackages.elmLib.patchNpmElm

source: https://noogle.dev/f/pkgs/elmPackages/elmLib/patchNpmElm/ (fetched 2026-12-08T04:00:53Z, noogle's nixpkgs master, not the pin this reference was generated from)

### patchNpmElm

## pkgs.elmPackages.elmLib.patchNpmElm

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
pkg:
    pkg.override (old: {
      preRebuild = (old.preRebuild or "") + ''
        rm node_modules/elm/install.js
        echo "console.log('Nixpkgs\' version of Elm will be used');" > node_modules/elm/install.js
      '';
      postInstall = (old.postInstall or "") + ''
        ln -sf ${elm}/bin/elm node_modules/elm/bin/elm
      '';
    })

```
