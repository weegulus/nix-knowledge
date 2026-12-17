+++
name = "nix-pkgs-appimagetools-wraptype2-extenddrvargs"
description = "pkgs.appimageTools.wrapType2.extendDrvArgs -- extendDrvArgs pkgs.appimageTools.wrapType2.extendDrvArgs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appimagetools-wraptype2-extenddrvargs", "pkgs-appimagetools-wraptype1-extenddrvargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appimageTools.wrapType2.extendDrvArgs

source: https://noogle.dev/f/pkgs/appimageTools/wrapType2/extendDrvArgs/ (fetched 2026-12-08T03:56:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.appimageTools.wrapType1.extendDrvArgs`

### extendDrvArgs

## pkgs.appimageTools.wrapType2.extendDrvArgs

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.appimageTools.wrapType1.extendDrvArgs

### Implementation

The following is the current implementation of this function.

```
finalAttrs: args: {
      contents = extract (
        lib.filterAttrs (
          key: value:
          builtins.elem key [
            "pname"
            "version"
            "src"
          ]
        ) finalAttrs
      );

      # passthru src to make nix-update work
      # hack to keep the origin position (unsafeGetAttrPos)
      passthru =
        lib.pipe finalAttrs [
          lib.attrNames
          (lib.remove "src")
          (removeAttrs finalAttrs)
        ]
        // args.passthru or { };
    }

```
