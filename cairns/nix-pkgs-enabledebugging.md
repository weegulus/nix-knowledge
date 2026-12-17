+++
name = "nix-pkgs-enabledebugging"
description = "pkgs.enableDebugging -- intended to be used like nix-build -E 'with import { }; enableDebugging fooPackage' Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-enabledebugging"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.enableDebugging

source: https://noogle.dev/f/pkgs/enableDebugging/ (fetched 2026-12-08T04:02:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

### enableDebugging

## pkgs.enableDebugging

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

intended to be used like nix-build -E 'with import { }; enableDebugging fooPackage'

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
enableDebugging = pkg: pkg.override { stdenv = stdenvAdapters.keepDebugInfo pkg.stdenv; };

```
