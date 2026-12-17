+++
name = "nix-pkgs-haskell-lib-buildfromsdist"
description = "pkgs.haskell.lib.buildFromSdist -- Build a source distribution tarball instead of using the source files directly."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-buildfromsdist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.buildFromSdist

source: https://noogle.dev/f/pkgs/haskell/lib/buildFromSdist/ (fetched 2026-12-08T04:04:17Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildFromSdist

## pkgs.haskell.lib.buildFromSdist

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Build a source distribution tarball instead of using the source files directly. The effect is that the package is built as if it were published on hackage. This can be used as a test for the source distribution, assuming the build fails when packaging mistakes are in the cabal file.

A faster implementation using `cabal-install` is available as `buildFromCabalSdist` in your Haskell package set.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
buildFromSdist =
    pkg:
    overrideCabal (drv: {
      src = "${sdistTarball pkg}/${pkg.pname}-${pkg.version}.tar.gz";

      # Revising, jailbreaking and patches have been handled in sdistTarball
      revision = null;
      editedCabalFile = null;
      jailbreak = false;
      patches = [ ];
    }) pkg;

```
