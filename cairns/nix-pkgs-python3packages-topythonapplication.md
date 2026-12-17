+++
name = "nix-pkgs-python3packages-topythonapplication"
description = "pkgs.python3Packages.toPythonApplication -- Convert a Python library to an application."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-python3packages-topythonapplication"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.python3Packages.toPythonApplication

source: https://noogle.dev/f/pkgs/python3Packages/toPythonApplication/ (fetched 2026-12-08T04:07:51Z, noogle's nixpkgs master, not the pin this reference was generated from)

### toPythonApplication

## pkgs.python3Packages.toPythonApplication

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Convert a Python library to an application.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
toPythonApplication =
    drv:
    drv.overrideAttrs (oldAttrs: {
      passthru = (oldAttrs.passthru or { }) // {
        # Remove Python prefix from name so we have a "normal" name.
        # While the prefix shows up in the store path, it won't be
        # used by `nix-env`.
        name = removePythonPrefix oldAttrs.name;
        pythonModule = false;
      };
    });

```
