+++
name = "nix-lib-modules-importtoml"
description = "lib.modules.importTOML -- Use this function to import a TOML file as NixOS configuration."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-importtoml"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.importTOML

source: https://noogle.dev/f/lib/modules/importTOML/ (fetched 2026-12-08T03:42:54Z, noogle's nixpkgs master, not the pin this reference was generated from)

### importTOML

## lib.modules.importTOML

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Use this function to import a TOML file as NixOS configuration.

modules.importTOML :: path -> attrs

### Inputs

`file`

1. Function argument

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
importTOML = file: {
    _file = file;
    config = lib.importTOML file;
  };

```
