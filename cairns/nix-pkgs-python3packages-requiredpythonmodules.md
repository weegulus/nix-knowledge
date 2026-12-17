+++
name = "nix-pkgs-python3packages-requiredpythonmodules"
description = "pkgs.python3Packages.requiredPythonModules -- Get list of required Python modules given a list of derivations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-requiredpythonmodules"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.requiredPythonModules

source: https://noogle.dev/f/pkgs/python3Packages/requiredPythonModules/ (fetched 2026-12-08T04:07:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

### requiredPythonModules

## pkgs.python3Packages.requiredPythonModules

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Get list of required Python modules given a list of derivations.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
requiredPythonModules =
    drvs:
    let
      modules = lib.filter hasPythonModule drvs;
    in
    lib.unique (
      [ python ] ++ modules ++ lib.concatLists (lib.catAttrs "requiredPythonModules" modules)
    );

```
