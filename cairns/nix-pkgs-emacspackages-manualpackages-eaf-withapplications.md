+++
name = "nix-pkgs-emacspackages-manualpackages-eaf-withapplications"
description = "pkgs.emacsPackages.manualPackages.eaf.withApplications -- withApplications pkgs.emacsPackages.manualPackages.eaf.withApplications Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-emacspackages-manualpackages-eaf-withapplications", "pkgs-emacspackages-eaf-withapplications"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.emacsPackages.manualPackages.eaf.withApplications

source: https://noogle.dev/f/pkgs/emacsPackages/manualPackages/eaf/withApplications/ (fetched 2026-12-08T04:01:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.emacsPackages.eaf.withApplications`

### withApplications

## pkgs.emacsPackages.manualPackages.eaf.withApplications

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.emacsPackages.eaf.withApplications

### Implementation

The following is the current implementation of this function.

```
enabledApps:
    emacs-application-framework.override {
      inherit enabledApps;
    }

```
