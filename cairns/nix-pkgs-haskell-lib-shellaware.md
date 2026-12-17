+++
name = "nix-pkgs-haskell-lib-shellaware"
description = "pkgs.haskell.lib.shellAware -- nix-shell evaluation, return a nix-shell optimized environment."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-haskell-lib-shellaware"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.haskell.lib.shellAware

source: https://noogle.dev/f/pkgs/haskell/lib/shellAware/ (fetched 2026-12-08T04:05:38Z, noogle's nixpkgs master, not the pin this reference was generated from)

### shellAware

## pkgs.haskell.lib.shellAware

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

nix-shell evaluation, return a nix-shell optimized environment.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
shellAware = p: if lib.inNixShell then p.env else p;

```
