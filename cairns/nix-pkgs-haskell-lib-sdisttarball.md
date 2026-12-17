+++
name = "nix-pkgs-haskell-lib-sdisttarball"
description = "pkgs.haskell.lib.sdistTarball -- Create a source distribution tarball like those found on hackage, instead of building the package."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-sdisttarball"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.sdistTarball

source: https://noogle.dev/f/pkgs/haskell/lib/sdistTarball/ (fetched 2026-12-08T04:05:34Z, noogle's nixpkgs master, not the pin this reference was generated from)

### sdistTarball

## pkgs.haskell.lib.sdistTarball

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a source distribution tarball like those found on hackage, instead of building the package.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
sdistTarball =
    pkg:
    lib.overrideDerivation pkg (drv: {
      name = "${drv.pname}-source-${drv.version}";
      # Since we disable the haddock phase, we also need to override the
      # outputs since the separate doc output will not be produced.
      outputs = [ "out" ];
      buildPhase = "./Setup sdist";
      haddockPhase = ":";
      checkPhase = ":";
      installPhase = "install -D dist/${drv.pname}-*.tar.gz $out/${drv.pname}-${drv.version}.tar.gz";
      fixupPhase = ":";
    });

```
