---
source: cairns/nix-pkgs-pkgsmodule.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-pkgsmodule]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.pkgsModule -- A NixOS/home-manager/arion/...

# pkgs.pkgsModule

source: https://noogle.dev/f/pkgs/pkgsModule/ (fetched 2026-12-08T04:07:14Z, noogle's nixpkgs master, not the pin this reference was generated from)

### pkgsModule

## pkgs.pkgsModule

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

A NixOS/home-manager/arion/... module that sets the `pkgs` module argument.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
pkgsModule =
    { options, ... }:
    {
      config =
        if options ? nixpkgs.pkgs then
          {
            # legacy / nixpkgs.nix style
            nixpkgs.pkgs = pkgs;
          }
        else
          {
            # minimal
            _module.args.pkgs = pkgs;
          };
    };

```

## Related cairns

- [[nix-reference]]
