+++
name = "nix-pkgs-haskell-lib-documentationtarball"
description = "pkgs.haskell.lib.documentationTarball -- Create a documentation tarball suitable for uploading to Hackage instead of building the package."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-documentationtarball"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.documentationTarball

source: https://noogle.dev/f/pkgs/haskell/lib/documentationTarball/ (fetched 2026-12-08T04:04:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

### documentationTarball

## pkgs.haskell.lib.documentationTarball

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a documentation tarball suitable for uploading to Hackage instead of building the package.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
documentationTarball =
    pkg:
    pkgs.lib.overrideDerivation pkg (drv: {
      name = "${drv.name}-docs";
      # Like sdistTarball, disable the "doc" output here.
      outputs = [ "out" ];
      buildPhase = ''
        runHook preHaddock
        ./Setup haddock --for-hackage
        runHook postHaddock
      '';
      haddockPhase = ":";
      checkPhase = ":";
      installPhase = ''
        runHook preInstall
        mkdir -p "$out"
        tar --format=ustar \
          -czf "$out/${drv.name}-docs.tar.gz" \
          -C dist/doc/html "${drv.name}-docs"
        runHook postInstall
      '';
    });

```
