+++
name = "nix-pkgs-hunspellwithdicts"
description = "pkgs.hunspellWithDicts -- hunspellWithDicts pkgs.hunspellWithDicts Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-hunspellwithdicts"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.hunspellWithDicts

source: https://noogle.dev/f/pkgs/hunspellWithDicts/ (fetched 2026-12-08T04:05:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

### hunspellWithDicts

## pkgs.hunspellWithDicts

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
dicts:
    lib.warn "hunspellWithDicts is deprecated, please use hunspell.withDicts instead."
      hunspell.withDicts
      (_: dicts)

```
