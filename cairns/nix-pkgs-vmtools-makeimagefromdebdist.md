+++
name = "nix-pkgs-vmtools-makeimagefromdebdist"
description = "pkgs.vmTools.makeImageFromDebDist -- Helper function that combines debClosureGenerator and fillDiskWithDebs to generate a disk image from a set of package names."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-makeimagefromdebdist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.makeImageFromDebDist

source: https://noogle.dev/f/pkgs/vmTools/makeImageFromDebDist/ (fetched 2026-12-08T04:11:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeImageFromDebDist

## pkgs.vmTools.makeImageFromDebDist

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Helper function that combines debClosureGenerator and fillDiskWithDebs to generate a disk image from a set of package names.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeImageFromDebDist =
    {
      name,
      fullName,
      size ? 4096,
      urlPrefix,
      packagesList ? "",
      packagesLists ? [ packagesList ],
      packages,
      extraPackages ? [ ],
      postInstall ? "",
      extraDebs ? [ ],
      createRootFS ? defaultCreateRootFS,
      QEMU_OPTS ? "",
      memSize ? 512,
      ...
    }@args:

    let
      expr = debClosureGenerator {
        inherit name packagesLists urlPrefix;
        packages = packages ++ extraPackages;
      };
    in
    (fillDiskWithDebs (
      {
        inherit
          name
          fullName
          size
          postInstall
          createRootFS
          QEMU_OPTS
          memSize
          ;
        debs = import expr { inherit fetchurl; } ++ extraDebs;
      }
      // args
    ))
    // {
      inherit expr;
    };

```
