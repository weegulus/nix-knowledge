+++
name = "nix-pkgs-python3packages-makepythonpath"
description = "pkgs.python3Packages.makePythonPath -- providing Python modules."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-makepythonpath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.makePythonPath

source: https://noogle.dev/f/pkgs/python3Packages/makePythonPath/ (fetched 2026-12-08T04:07:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makePythonPath

## pkgs.python3Packages.makePythonPath

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

providing Python modules.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makePythonPath = drvs: lib.makeSearchPath python.sitePackages (requiredPythonModules drvs);

```
