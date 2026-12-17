+++
name = "nix-lib-types-deferredmodulewith"
description = "lib.types.deferredModuleWith -- options declared via `config`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-deferredmodulewith"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.deferredModuleWith

source: https://noogle.dev/f/lib/types/deferredModuleWith/ (fetched 2026-12-08T03:54:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

### deferredModuleWith

## lib.types.deferredModuleWith

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

options declared via `config`.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
deferredModuleWith =
    attrs@{
      staticModules ? [ ],
    }:
    mkOptionType {
      name = "deferredModule";
      description = "module";
      descriptionClass = "noun";
      check = x: isAttrs x || isFunction x || path.check x;
      merge = loc: defs: {
        imports =
          staticModules
          ++ map (
            def: lib.setDefaultModuleLocation "${def.file}, via option ${showOption loc}" def.value
          ) defs;
      };
      inherit (submoduleWith { modules = staticModules; })
        getSubOptions
        getSubModules
        ;
      substSubModules =
        m:
        deferredModuleWith (
          attrs
          // {
            staticModules = m;
          }
        );
      functor = defaultFunctor "deferredModuleWith" // {
        type = lib.types.deferredModuleWith;
        payload = {
          inherit staticModules;
        };
        binOp = lhs: rhs: {
          staticModules = lhs.staticModules ++ rhs.staticModules;
        };
      };
    };

```
