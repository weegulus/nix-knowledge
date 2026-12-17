+++
name = "nix-pkgs-onlybin"
description = "pkgs.onlyBin -- Produce a derivation that links to the target derivation's `/bin`, and only `/bin`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-onlybin"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.onlyBin

source: https://noogle.dev/f/pkgs/onlyBin/ (fetched 2026-12-08T04:07:07Z, noogle's nixpkgs master, not the pin this reference was generated from)

### onlyBin

## pkgs.onlyBin

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Produce a derivation that links to the target derivation's `/bin`, and only `/bin`.

This is useful when your favourite package doesn't have a separate bin output and other contents of the package's output (e.g. setup hooks) cause trouble when used in your environment.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
onlyBin =
    drv:
    runCommand "${drv.name}-only-bin" { } ''
      mkdir -p $out
      ln -s ${lib.getBin drv}/bin $out/bin
    '';

```
