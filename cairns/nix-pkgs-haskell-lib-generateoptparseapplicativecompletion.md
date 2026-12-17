+++
name = "nix-pkgs-haskell-lib-generateoptparseapplicativecompletion"
description = "pkgs.haskell.lib.generateOptparseApplicativeCompletion -- Retained for backwards compatibility."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-generateoptparseapplicativecompletion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.generateOptparseApplicativeCompletion

source: https://noogle.dev/f/pkgs/haskell/lib/generateOptparseApplicativeCompletion/ (fetched 2026-12-08T04:05:14Z, noogle's nixpkgs master, not the pin this reference was generated from)

### generateOptparseApplicativeCompletion

## pkgs.haskell.lib.generateOptparseApplicativeCompletion

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Retained for backwards compatibility. Use haskell.packages.*.generateOptparseApplicativeCompletions which is cross aware instead.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
generateOptparseApplicativeCompletion =
    command: pkg:
    lib.warnIf (lib.oldestSupportedReleaseIsAtLeast 2211)
      "haskellLib.generateOptparseApplicativeCompletion is deprecated in favor of haskellPackages.generateOptparseApplicativeCompletions (plural!). Please change ${pkg.name} to use the latter and make sure it uses its matching haskell.packages set!"
      (__generateOptparseApplicativeCompletion command pkg);

```
