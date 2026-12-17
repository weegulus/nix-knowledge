+++
name = "nix-pkgs-python3packages-haspythonmodule"
description = "pkgs.python3Packages.hasPythonModule -- Check whether a derivation provides a Python module."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-haspythonmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.hasPythonModule

source: https://noogle.dev/f/pkgs/python3Packages/hasPythonModule/ (fetched 2026-12-08T04:07:32Z, noogle's nixpkgs master, not the pin this reference was generated from)

### hasPythonModule

## pkgs.python3Packages.hasPythonModule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Check whether a derivation provides a Python module.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
hasPythonModule = drv: drv ? pythonModule && drv.pythonModule == python;

```
