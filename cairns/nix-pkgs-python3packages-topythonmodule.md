+++
name = "nix-pkgs-python3packages-topythonmodule"
description = "pkgs.python3Packages.toPythonModule -- Convert derivation to a Python module."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-topythonmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.toPythonModule

source: https://noogle.dev/f/pkgs/python3Packages/toPythonModule/ (fetched 2026-12-08T04:07:53Z, noogle's nixpkgs master, not the pin this reference was generated from)

### toPythonModule

## pkgs.python3Packages.toPythonModule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Convert derivation to a Python module.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
toPythonModule =
    drv:
    drv.overrideAttrs (oldAttrs: {
      # Use passthru in order to prevent rebuilds when possible.
      passthru = (oldAttrs.passthru or { }) // {
        pythonModule = python;
        pythonPath = [ ]; # Deprecated, for compatibility.
        requiredPythonModules = builtins.addErrorContext "while calculating requiredPythonModules for ${drv.name or drv.pname}:" (
          requiredPythonModules drv.propagatedBuildInputs
        );
      };
    });

```
