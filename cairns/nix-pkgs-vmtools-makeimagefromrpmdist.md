+++
name = "nix-pkgs-vmtools-makeimagefromrpmdist"
description = "pkgs.vmTools.makeImageFromRPMDist -- Helper function that combines rpmClosureGenerator and fillDiskWithRPMs to generate a disk image from a set of package names."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-makeimagefromrpmdist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.makeImageFromRPMDist

source: https://noogle.dev/f/pkgs/vmTools/makeImageFromRPMDist/ (fetched 2026-12-08T04:11:32Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeImageFromRPMDist

## pkgs.vmTools.makeImageFromRPMDist

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Helper function that combines rpmClosureGenerator and fillDiskWithRPMs to generate a disk image from a set of package names.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeImageFromRPMDist =
    {
      name,
      fullName,
      size ? 4096,
      urlPrefix ? "",
      urlPrefixes ? [ urlPrefix ],
      packagesList ? "",
      packagesLists ? [ packagesList ],
      packages,
      extraPackages ? [ ],
      preInstall ? "",
      postInstall ? "",
      archs ? [
        "noarch"
        "i386"
      ],
      runScripts ? true,
      createRootFS ? defaultCreateRootFS,
      QEMU_OPTS ? "",
      memSize ? 512,
      unifiedSystemDir ? false,
    }:

    fillDiskWithRPMs {
      inherit
        name
        fullName
        size
        preInstall
        postInstall
        runScripts
        createRootFS
        unifiedSystemDir
        QEMU_OPTS
        memSize
        ;
      rpms = import (rpmClosureGenerator {
        inherit
          name
          packagesLists
          urlPrefixes
          archs
          ;
        packages = packages ++ extraPackages;
      }) { inherit fetchurl; };
    };

```
