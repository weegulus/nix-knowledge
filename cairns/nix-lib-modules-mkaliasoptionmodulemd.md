+++
name = "nix-lib-modules-mkaliasoptionmodulemd"
description = "lib.modules.mkAliasOptionModuleMD -- Like ‘mkRenamedOptionModule’, but doesn't show a warning."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkaliasoptionmodulemd", "lib-mkaliasoptionmodule", "lib-mkaliasoptionmodulemd", "lib-modules-mkaliasoptionmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkAliasOptionModuleMD

source: https://noogle.dev/f/lib/modules/mkAliasOptionModuleMD/ (fetched 2026-12-08T03:43:12Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkAliasOptionModule`, `lib.mkAliasOptionModuleMD`, `lib.modules.mkAliasOptionModule`

### mkAliasOptionModuleMD

## lib.modules.mkAliasOptionModuleMD

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Like ‘mkRenamedOptionModule’, but doesn't show a warning.

### Inputs

`from`

1. Function argument

`to`

2. Function argument

##### Noogle detected

### Aliases

- lib.mkAliasOptionModule
- lib.mkAliasOptionModuleMD
- lib.modules.mkAliasOptionModule

### Implementation

The following is the current implementation of this function.

```
mkAliasOptionModule =
    from: to:
    doRename {
      inherit from to;
      visible = true;
      warn = false;
      use = id;
    };

```
