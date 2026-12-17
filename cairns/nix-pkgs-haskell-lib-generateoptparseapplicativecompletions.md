+++
name = "nix-pkgs-haskell-lib-generateoptparseapplicativecompletions"
description = "pkgs.haskell.lib.generateOptparseApplicativeCompletions -- Retained for backwards compatibility."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-generateoptparseapplicativecompletions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.generateOptparseApplicativeCompletions

source: https://noogle.dev/f/pkgs/haskell/lib/generateOptparseApplicativeCompletions/ (fetched 2026-12-08T04:05:15Z, noogle's nixpkgs master, not the pin this reference was generated from)

### generateOptparseApplicativeCompletions

## pkgs.haskell.lib.generateOptparseApplicativeCompletions

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Retained for backwards compatibility. Use haskell.packages.*.generateOptparseApplicativeCompletions which is cross aware instead.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
generateOptparseApplicativeCompletions =
    commands: pkg:
    lib.warnIf (lib.oldestSupportedReleaseIsAtLeast 2211)
      "haskellLib.generateOptparseApplicativeCompletions is deprecated in favor of haskellPackages.generateOptparseApplicativeCompletions. Please change ${pkg.name} to use the latter and make sure it uses its matching haskell.packages set!"
      (pkgs.lib.foldr __generateOptparseApplicativeCompletion pkg commands);

```
