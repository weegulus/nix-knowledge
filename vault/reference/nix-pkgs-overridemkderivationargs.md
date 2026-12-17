---
source: cairns/nix-pkgs-overridemkderivationargs.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-overridemkderivationargs]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.overrideMkDerivationArgs -- Modify a stdenv so as to extend `mkDerivation`'s arguments.

# pkgs.overrideMkDerivationArgs

source: https://noogle.dev/f/pkgs/overrideMkDerivationArgs/ (fetched 2026-12-08T04:07:11Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrideMkDerivationArgs

## pkgs.overrideMkDerivationArgs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Modify a stdenv so as to extend `mkDerivation`'s arguments. A stronger version of `addAttrsToDerivation`.

Example: requireCcache = overrideMkDerivationArgs (oldAttrs: { requiredSystemFeatures = oldAttrs.requiredSystemFeatures or [ ] ++ [ "ccache" ]; });

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
overrideMkDerivationArgs =
    extension: stdenv:
    stdenv.override (old: {
      mkDerivationFromStdenv = extendMkDerivationArgs old extension;
    });

```

## Related cairns

- [[nix-reference]]
