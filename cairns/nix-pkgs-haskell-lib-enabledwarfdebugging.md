+++
name = "nix-pkgs-haskell-lib-enabledwarfdebugging"
description = "pkgs.haskell.lib.enableDWARFDebugging -- Useful for debugging segfaults with gdb."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-enabledwarfdebugging"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.enableDWARFDebugging

source: https://noogle.dev/f/pkgs/haskell/lib/enableDWARFDebugging/ (fetched 2026-12-08T04:05:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

### enableDWARFDebugging

## pkgs.haskell.lib.enableDWARFDebugging

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Useful for debugging segfaults with gdb. This includes dontStrip.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
enableDWARFDebugging =
    drv:
    # -g: enables debugging symbols
    # --disable-*-stripping: tell GHC not to strip resulting binaries
    # dontStrip: see above
    appendConfigureFlag "--ghc-options=-g --disable-executable-stripping --disable-library-stripping" (
      dontStrip drv
    );

```
