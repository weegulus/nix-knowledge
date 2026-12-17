+++
name = "nix-lib-modules-pushdownproperties"
description = "lib.modules.pushDownProperties -- pushDownProperties lib.modules.pushDownProperties Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-pushdownproperties", "lib-pushdownproperties"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.pushDownProperties

source: https://noogle.dev/f/lib/modules/pushDownProperties/ (fetched 2026-12-08T03:43:39Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.pushDownProperties`

### pushDownProperties

## lib.modules.pushDownProperties

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.pushDownProperties

### Implementation

The following is the current implementation of this function.

```
cfg:
    if cfg ? _type then
      if cfg._type == "if" then
        pushDownContent (_: mkIf cfg.condition) cfg.content
      else if cfg._type == "merge" then
        concatMap pushDownProperties cfg.contents
      else if cfg._type == "override" then
        pushDownContent (_: mkOverride cfg.priority) cfg.content
      # FIXME: handle mkOrder?
      else
        [ cfg ]
    else
      [ cfg ]

```
