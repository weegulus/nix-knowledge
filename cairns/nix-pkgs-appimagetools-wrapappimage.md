+++
name = "nix-pkgs-appimagetools-wrapappimage"
description = "pkgs.appimageTools.wrapAppImage -- wrapAppImage pkgs.appimageTools.wrapAppImage Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appimagetools-wrapappimage"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appimageTools.wrapAppImage

source: https://noogle.dev/f/pkgs/appimageTools/wrapAppImage/ (fetched 2026-12-08T03:56:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### wrapAppImage

## pkgs.appimageTools.wrapAppImage

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
      # Adds the fixed-point style support
      __functor =
        self: fpargs:
        transformDrv (
          constructDrv (
            final:
            let
              previous = if isFunction fpargs then fpargs final else fpargs;
            in
            removeAttrs previous excludeDrvArgNames // extendDrvArgs final previous
          )
        );

      __functionArgs = removeAttrs (
        # Inherit the __functionArgs from the base build helper
        optionalAttrs inheritFunctionArgs (removeAttrs (functionArgs constructDrv) excludeDrvArgNames)
        # Recover the __functionArgs from the derived build helper
        // functionArgs (extendDrvArgs { })
      ) excludeFunctionArgNames;

      inherit
        # Expose to the result build helper.
        constructDrv
        excludeDrvArgNames
        extendDrvArgs
        transformDrv
        ;
    }

```
