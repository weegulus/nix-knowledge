+++
name = "nix-lib-modules-mkremovedoptionmodule"
description = "lib.modules.mkRemovedOptionModule -- Returns a module that causes a warning to be shown if the specified option is defined."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mkremovedoptionmodule", "lib-mkremovedoptionmodule"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mkRemovedOptionModule

source: https://noogle.dev/f/lib/modules/mkRemovedOptionModule/ (fetched 2026-12-08T03:43:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkRemovedOptionModule`

### mkRemovedOptionModule

## lib.modules.mkRemovedOptionModule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Returns a module that causes a warning to be shown if the specified option is defined. For example,

mkRemovedOptionModule [ "boot" "loader" "grub" "bootDevice" ] ""

causes a assertion if the user defines boot.loader.grub.bootDevice.

replacementInstructions is a string that provides instructions on how to achieve the same functionality without the removed option, or alternatively a reasoning why the functionality is not needed. replacementInstructions SHOULD be provided!

### Inputs

`optionName`

1. Function argument

`replacementInstructions`

2. Function argument

##### Noogle detected

### Aliases

- lib.mkRemovedOptionModule

### Implementation

The following is the current implementation of this function.

```
mkRemovedOptionModule =
    optionName: replacementInstructions:
    { options, ... }:
    {
      options = setAttrByPath optionName (mkOption {
        visible = false;
        apply =
          x:
          throw "The option `${showOption optionName}' can no longer be used since it's been removed. ${replacementInstructions}";
      });
      config.assertions =
        let
          opt = getAttrFromPath optionName options;
        in
        [
          {
            assertion = !opt.isDefined;
            message = ''
              The option definition `${showOption optionName}' in ${showFiles opt.files} no longer has any effect; please remove it.
              ${replacementInstructions}
            '';
          }
        ];
    };

```
