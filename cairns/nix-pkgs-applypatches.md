+++
name = "nix-pkgs-applypatches"
description = "pkgs.applyPatches -- Applies a list of patches to a source directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-applypatches"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.applyPatches

source: https://noogle.dev/f/pkgs/applyPatches/ (fetched 2026-12-08T03:56:28Z, noogle's nixpkgs master, not the pin this reference was generated from)

### applyPatches

## pkgs.applyPatches

Functor

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Applies a list of patches to a source directory.

### Example

Patching nixpkgs:

```
applyPatches {
  src = pkgs.path;
  patches = [
    (pkgs.fetchpatch {
      url = "https://github.com/NixOS/nixpkgs/commit/1f770d20550a413e508e081ddc08464e9d08ba3d.patch";
      sha256 = "1nlzx171y3r3jbk0qhvnl711kmdk57jlq4na8f8bs8wz2pbffymr";
    })
  ];
}

```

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
