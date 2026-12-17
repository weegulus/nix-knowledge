+++
name = "nix-pkgs-haskell-lib-checkunusedpackages"
description = "pkgs.haskell.lib.checkUnusedPackages -- Add a post-build check to verify that dependencies declared in the cabal file are actually used."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-checkunusedpackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.checkUnusedPackages

source: https://noogle.dev/f/pkgs/haskell/lib/checkUnusedPackages/ (fetched 2026-12-08T04:04:21Z, noogle's nixpkgs master, not the pin this reference was generated from)

### checkUnusedPackages

## pkgs.haskell.lib.checkUnusedPackages

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Add a post-build check to verify that dependencies declared in the cabal file are actually used.

The first attrset argument can be used to configure the strictness of this check and a list of ignored package names that would otherwise cause false alarms.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
checkUnusedPackages =
    {
      ignoreEmptyImports ? false,
      ignoreMainModule ? false,
      ignorePackages ? [ ],
    }:
    drv:
    overrideCabal (_drv: {
      postBuild =
        let
          args = lib.concatStringsSep " " (
            lib.optional ignoreEmptyImports "--ignore-empty-imports"
            ++ lib.optional ignoreMainModule "--ignore-main-module"
            ++ map (pkg: "--ignore-package ${pkg}") ignorePackages
          );
        in
        "${pkgs.haskellPackages.packunused}/bin/packunused" + lib.optionalString (args != "") " ${args}";
    }) (appendConfigureFlag "--ghc-option=-ddump-minimal-imports" drv);

```
