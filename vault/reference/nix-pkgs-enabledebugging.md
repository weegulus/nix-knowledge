---
source: cairns/nix-pkgs-enabledebugging.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-enabledebugging]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.enableDebugging -- intended to be used like nix-build -E 'with import { }; enableDebugging fooPackage' Noogle detected Implementation The following is the current implementation of this function.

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

## Related cairns

- [[nix-reference]]
