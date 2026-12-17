+++
name = "nix-pkgs-generatesplicesformkscope"
description = "pkgs.generateSplicesForMkScope -- generate 'otherSplices' for 'makeScopeWithSplicing' Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-generatesplicesformkscope"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.generateSplicesForMkScope

source: https://noogle.dev/f/pkgs/generateSplicesForMkScope/ (fetched 2026-12-08T04:03:41Z, noogle's nixpkgs master, not the pin this reference was generated from)

### generateSplicesForMkScope

## pkgs.generateSplicesForMkScope

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

generate 'otherSplices' for 'makeScopeWithSplicing'

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
generateSplicesForMkScope =
    attrs:
    let
      split =
        X:
        [ X ]
        ++ (
          if builtins.isList attrs then
            attrs
          else if builtins.isString attrs then
            lib.splitString "." attrs
          else
            throw "generateSplicesForMkScope must be passed a list of string or string"
        );
      bad = throw "attribute should be found";
    in
    {
      selfBuildBuild = lib.attrByPath (split "pkgsBuildBuild") bad pkgs;
      selfBuildHost = lib.attrByPath (split "pkgsBuildHost") bad pkgs;
      selfBuildTarget = lib.attrByPath (split "pkgsBuildTarget") bad pkgs;
      selfHostHost = lib.attrByPath (split "pkgsHostHost") bad pkgs;
      selfHostTarget = lib.attrByPath (split "pkgsHostTarget") bad pkgs;
      selfTargetTarget = lib.attrByPath (split "pkgsTargetTarget") { } pkgs;
    };

```
