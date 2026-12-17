+++
name = "nix-pkgs-mkrocqpackages"
description = "pkgs.mkRocqPackages -- The function `mkRocqPackages` takes as input a derivation for Rocq and produces a set of libraries built with that specific Rocq."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-mkrocqpackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.mkRocqPackages

source: https://noogle.dev/f/pkgs/mkRocqPackages/ (fetched 2026-12-08T04:06:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkRocqPackages

## pkgs.mkRocqPackages

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

The function `mkRocqPackages` takes as input a derivation for Rocq and produces a set of libraries built with that specific Rocq. More libraries are known to this function than what is compatible with that version of Rocq. Therefore, libraries that are not known to be compatible are removed (filtered out) from the resulting set. For meta-programming purposes (inspecting the derivations rather than building the libraries) this filtering can be disabled by setting a `dontFilter` attribute into the Rocq derivation.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mkRocqPackages =
    rocq-core:
    let
      self = lib.makeScope newScope (lib.flip mkRocqPackages' rocq-core);
    in
    self.filterPackages (!rocq-core.dontFilter or false);

```
