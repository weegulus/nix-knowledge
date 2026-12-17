+++
name = "nix-pkgs-mkcoqpackages"
description = "pkgs.mkCoqPackages -- The function `mkCoqPackages` takes as input a derivation for Coq and produces a set of libraries built with that specific Coq."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-mkcoqpackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.mkCoqPackages

source: https://noogle.dev/f/pkgs/mkCoqPackages/ (fetched 2026-12-08T04:06:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkCoqPackages

## pkgs.mkCoqPackages

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

The function `mkCoqPackages` takes as input a derivation for Coq and produces a set of libraries built with that specific Coq. More libraries are known to this function than what is compatible with that version of Coq. Therefore, libraries that are not known to be compatible are removed (filtered out) from the resulting set. For meta-programming purposes (inspecting the derivations rather than building the libraries) this filtering can be disabled by setting a `dontFilter` attribute into the Coq derivation.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mkCoqPackages =
    coq:
    let
      self = lib.makeScope newScope (lib.flip mkCoqPackages' coq);
    in
    self.filterPackages (!coq.dontFilter or false);

```
