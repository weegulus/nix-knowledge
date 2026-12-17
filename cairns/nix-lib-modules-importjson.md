+++
name = "nix-lib-modules-importjson"
description = "lib.modules.importJSON -- Use this function to import a JSON file as NixOS configuration."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-importjson"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.importJSON

source: https://noogle.dev/f/lib/modules/importJSON/ (fetched 2026-12-08T03:42:52Z, noogle's nixpkgs master, not the pin this reference was generated from)

### importJSON

## lib.modules.importJSON

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Use this function to import a JSON file as NixOS configuration.

modules.importJSON :: path -> attrs

### Inputs

`file`

1. Function argument

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
importJSON = file: {
    _file = file;
    config = lib.importJSON file;
  };

```
