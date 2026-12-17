+++
name = "nix-pkgs-vscodium-fhswithpackages"
description = "pkgs.vscodium-fhsWithPackages -- vscodium-fhsWithPackages pkgs.vscodium-fhsWithPackages Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vscodium-fhswithpackages", "pkgs-antigravity-ide-fhswithpackages", "pkgs-code-cursor-fhswithpackages", "pkgs-kiro-fhswithpackages", "pkgs-vscode-fhswithpackages"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vscodium-fhsWithPackages

source: https://noogle.dev/f/pkgs/vscodium-fhsWithPackages/ (fetched 2026-12-08T04:11:45Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.antigravity-ide-fhsWithPackages`, `pkgs.code-cursor-fhsWithPackages`, `pkgs.kiro-fhsWithPackages`, `pkgs.vscode-fhsWithPackages`

### vscodium-fhsWithPackages

## pkgs.vscodium-fhsWithPackages

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.antigravity-ide-fhsWithPackages
- pkgs.code-cursor-fhsWithPackages
- pkgs.kiro-fhsWithPackages
- pkgs.vscode-fhsWithPackages

### Implementation

The following is the current implementation of this function.

```
f:
        (fhs { additionalPkgs = f; }).overrideAttrs (old: {
          strictDeps = true;
          __structuredAttrs = true;
        })

```
