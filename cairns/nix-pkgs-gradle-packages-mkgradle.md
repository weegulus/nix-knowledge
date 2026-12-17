+++
name = "nix-pkgs-gradle-packages-mkgradle"
description = "pkgs.gradle-packages.mkGradle -- Calls the generated Gradle package with default arguments."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-gradle-packages-mkgradle"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.gradle-packages.mkGradle

source: https://noogle.dev/f/pkgs/gradle-packages/mkGradle/ (fetched 2026-12-08T04:03:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mkGradle

## pkgs.gradle-packages.mkGradle

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Calls the generated Gradle package with default arguments.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mkGradle = args: callPackage (mkGradle' args) { };

```
