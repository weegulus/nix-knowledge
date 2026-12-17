+++
name = "nix-pkgs-haskell-lib-setbuildtargets"
description = "pkgs.haskell.lib.setBuildTargets -- Set a specific build target instead of compiling all targets in the package."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-setbuildtargets"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.setBuildTargets

source: https://noogle.dev/f/pkgs/haskell/lib/setBuildTargets/ (fetched 2026-12-08T04:05:36Z, noogle's nixpkgs master, not the pin this reference was generated from)

### setBuildTargets

## pkgs.haskell.lib.setBuildTargets

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Set a specific build target instead of compiling all targets in the package. For example, imagine we have a .cabal file with a library, and 2 executables "dev" and "server". We can build only "server" and not wait on the compilation of "dev" by using setBuildTarget as follows:

setBuildTarget (callCabal2nix "thePackageName" thePackageSrc {}) "server"

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
setBuildTargets = drv: xs: compose.setBuildTargets xs drv;

```
