+++
name = "nix-lib-modules-fixupoptiontype"
description = "lib.modules.fixupOptionType -- mergeOptionDecls already applies it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-fixupoptiontype", "lib-fixupoptiontype"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.fixupOptionType

source: https://noogle.dev/f/lib/modules/fixupOptionType/ (fetched 2026-12-08T03:42:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.fixupOptionType`

### fixupOptionType

## lib.modules.fixupOptionType

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

mergeOptionDecls already applies it.

##### Noogle detected

### Aliases

- lib.fixupOptionType

### Implementation

The following is the current implementation of this function.

```
fixupOptionType =
    loc: opt:
    # With no submodules left to substitute, there's nothing to fix up.
    # This makes fixupOptionType idempotent.
    if opt.type.getSubModules or null == null || opt.options or [ ] == [ ] then
      if opt ? type then opt else opt // { type = types.unspecified; }
    else
      opt
      // {
        type = opt.type.substSubModules opt.options;
        options = [ ];
      };

```
