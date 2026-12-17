+++
name = "nix-lib-modules-mapdefinitionvalue"
description = "lib.modules.mapDefinitionValue -- Applies a function to the value inside a definition, preserving all surrounding properties (`mkForce`, `mkOrder`, `mkIf`, etc.)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mapdefinitionvalue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mapDefinitionValue

source: https://noogle.dev/f/lib/modules/mapDefinitionValue/ (fetched 2026-12-08T03:42:56Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mapDefinitionValue

## lib.modules.mapDefinitionValue

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Applies a function to the value inside a definition, preserving all surrounding properties (`mkForce`, `mkOrder`, `mkIf`, etc.).

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mapDefinitionValue =
    f: def:
    if def ? _type then
      if def._type == "merge" then
        def // { contents = map (mapDefinitionValue f) def.contents; }
      else if def._type == "if" then
        def // { content = mapDefinitionValue f def.content; }
      else if def._type == "override" then
        def // { content = mapDefinitionValue f def.content; }
      else if def._type == "order" then
        def // { content = mapDefinitionValue f def.content; }
      else if def._type == "definition" then
        def // { value = mapDefinitionValue f def.value; }
      else
        f def
    else
      f def;

```
