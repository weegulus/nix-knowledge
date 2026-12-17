+++
name = "nix-pkgs-haskell-lib-overridecabal"
description = "pkgs.haskell.lib.overrideCabal -- The function overrideCabal lets you alter the arguments to the mkDerivation function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-overridecabal"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.overrideCabal

source: https://noogle.dev/f/pkgs/haskell/lib/overrideCabal/ (fetched 2026-12-08T04:05:27Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrideCabal

## pkgs.haskell.lib.overrideCabal

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

The function overrideCabal lets you alter the arguments to the mkDerivation function.

Example:

First, note how the aeson package is constructed in hackage-packages.nix:

```
"aeson" = callPackage ({ mkDerivation, attoparsec, <snip>
                       }:
                         mkDerivation {
                           pname = "aeson";
                           <snip>
                           homepage = "https://github.com/bos/aeson";
                         })

```

The mkDerivation function of haskellPackages will take care of putting the homepage in the right place, in meta.

```
> haskellPackages.aeson.meta.homepage
"https://github.com/bos/aeson"

> x = haskell.lib.overrideCabal haskellPackages.aeson (old: { homepage = old.homepage + "#readme"; })
> x.meta.homepage
"https://github.com/bos/aeson#readme"

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
overrideCabal = drv: f: compose.overrideCabal f drv;

```
