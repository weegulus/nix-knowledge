+++
name = "nix-pkgs-emacspackagesfor"
description = "pkgs.emacsPackagesFor -- emacsPackagesFor pkgs.emacsPackagesFor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-emacspackagesfor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.emacsPackagesFor

source: https://noogle.dev/f/pkgs/emacsPackagesFor/ (fetched 2026-12-08T04:02:22Z, noogle's nixpkgs master, not the pin this reference was generated from)

### emacsPackagesFor

## pkgs.emacsPackagesFor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
emacs:
    import ./emacs-packages.nix {
      inherit lib;
      emacs' = emacs;
      pkgs' = pkgs; # default pkgs used for bootstrapping the emacs package set
    }

```
