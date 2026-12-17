+++
name = "nix-lib-modules-dischargeproperties"
description = "lib.modules.dischargeProperties -- Given a config value, expand mkMerge properties, and discharge any mkIf conditions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-dischargeproperties", "lib-dischargeproperties"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.dischargeProperties

source: https://noogle.dev/f/lib/modules/dischargeProperties/ (fetched 2026-12-08T03:42:40Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.dischargeProperties`

### dischargeProperties

## lib.modules.dischargeProperties

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Given a config value, expand mkMerge properties, and discharge any mkIf conditions. That is, this is the place where mkIf conditions are actually evaluated. The result is a list of config values. For example, ‘mkIf false x’ yields ‘[]’, ‘mkIf true x’ yields ‘[x]’, and

mkMerge [ 1 (mkIf true 2) (mkIf true (mkIf false 3)) ]

yields ‘[ 1 2 ]’.

### Inputs

`def`

1. Function argument

##### Noogle detected

### Aliases

- lib.dischargeProperties

### Implementation

The following is the current implementation of this function.

```
dischargeProperties =
    def:
    if def ? _type then
      if def._type == "if" then
        if def.condition == true then
          dischargeProperties def.content
        else if def.condition == false then
          [ ]
        else
          throw "‘mkIf’ called with a non-Boolean condition"
      else if def._type == "merge" then
        concatMap dischargeProperties def.contents
      else
        [ def ]
    else
      [ def ];

```
