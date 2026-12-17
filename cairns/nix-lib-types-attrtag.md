+++
name = "nix-lib-types-attrtag"
description = "lib.types.attrTag -- `types.attrTag` *`{ attr1 = option1; attr2 = option2; ..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-attrtag"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.attrTag

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:1590` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/types/attrTag/

`types.attrTag` *`{ attr1 = option1; attr2 = option2; ... }`*

An attribute set containing one attribute, whose name must be picked from
the attribute set (`attr1`, etc) and whose value consists of definitions that are valid for the corresponding option (`option1`, etc).

This type appears in the documentation as _attribute-tagged union_.

Example:

```nix
{ lib, ... }:
let inherit (lib) type mkOption;
in {
  options.toyRouter.rules = mkOption {
    description = ''
      Rules for a fictional packet routing service.
    '';
    type = types.attrsOf (
      types.attrTag {
        bounce = mkOption {
          description = "Send back a packet explaining why it wasn't forwarded.";
          type = types.submodule {
            options.errorMessage = mkOption { … };
          };
        };
        forward = mkOption {
          description = "Forward the packet.";
          type = types.submodule {
            options.destination = mkOption { … };
          };
        };
        drop = types.mkOption {
          description = "Drop the packet without sending anything back.";
          type = types.submodule {};
        };
      });
  };
  config.toyRouter.rules = {
    http = {
      bounce = {
        errorMessage = "Unencrypted HTTP is banned. You must always use https://.";
      };
    };
    ssh = { drop = {}; };
  };
}
```
