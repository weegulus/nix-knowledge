---
source: cairns/nix-pkgs-overridesetup.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-overridesetup]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.overrideSetup -- }; Noogle detected Implementation The following is the current implementation of this function.

# pkgs.overrideSetup

source: https://noogle.dev/f/pkgs/overrideSetup/ (fetched 2026-12-08T04:07:12Z, noogle's nixpkgs master, not the pin this reference was generated from)

### overrideSetup

## pkgs.overrideSetup

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

};

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
overrideSetup = stdenv: setupScript: stdenv.override { inherit setupScript; };

```

## Related cairns

- [[nix-reference]]
