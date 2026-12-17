+++
name = "nix-lib-modules-setdefaultmodulelocation"
description = "lib.modules.setDefaultModuleLocation -- Wrap a module with a default location for reporting errors."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-setdefaultmodulelocation", "lib-setdefaultmodulelocation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.setDefaultModuleLocation

source: https://noogle.dev/f/lib/modules/setDefaultModuleLocation/ (fetched 2026-12-08T03:43:40Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.setDefaultModuleLocation`

### setDefaultModuleLocation

## lib.modules.setDefaultModuleLocation

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Wrap a module with a default location for reporting errors.

### Inputs

`file`

1. Function argument

`m`

2. Function argument

##### Noogle detected

### Aliases

- lib.setDefaultModuleLocation

### Implementation

The following is the current implementation of this function.

```
setDefaultModuleLocation = file: m: {
    _file = file;
    imports = [ m ];
  };

```
