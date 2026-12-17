+++
name = "nix-pkgs-appimagetools-wraptype2-constructdrv-extenddrvargs"
description = "pkgs.appimageTools.wrapType2.constructDrv.extendDrvArgs -- extendDrvArgs pkgs.appimageTools.wrapType2.constructDrv.extendDrvArgs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appimagetools-wraptype2-constructdrv-extenddrvargs", "pkgs-appimagetools-wrapappimage-extenddrvargs", "pkgs-appimagetools-wraptype1-constructdrv-extenddrvargs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appimageTools.wrapType2.constructDrv.extendDrvArgs

source: https://noogle.dev/f/pkgs/appimageTools/wrapType2/constructDrv/extendDrvArgs/ (fetched 2026-12-08T03:56:22Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.appimageTools.wrapAppImage.extendDrvArgs`, `pkgs.appimageTools.wrapType1.constructDrv.extendDrvArgs`

### extendDrvArgs

## pkgs.appimageTools.wrapType2.constructDrv.extendDrvArgs

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.appimageTools.wrapAppImage.extendDrvArgs
- pkgs.appimageTools.wrapType1.constructDrv.extendDrvArgs

### Implementation

The following is the current implementation of this function.

```
finalAttrs:
      prev@{
        contents ? prev.src,
        extraPkgs ? pkgs: [ ],
        meta ? { },
        ...
      }:
      defaultFhsEnvArgs
      // {
        targetPkgs = pkgs: [ appimage-exec ] ++ defaultFhsEnvArgs.targetPkgs pkgs ++ extraPkgs pkgs;

        runScript = "appimage-exec.sh -w ${finalAttrs.contents or prev.src} --";

        meta = {
          sourceProvenance = with lib.sourceTypes; [ binaryNativeCode ];
        }
        // meta;
      }

```
