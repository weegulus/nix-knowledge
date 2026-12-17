+++
name = "nix-pkgs-wrapkakoune"
description = "pkgs.wrapKakoune -- wrapKakoune pkgs.wrapKakoune Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-wrapkakoune"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.wrapKakoune

source: https://noogle.dev/f/pkgs/wrapKakoune/ (fetched 2026-12-08T04:12:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### wrapKakoune

## pkgs.wrapKakoune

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
kakoune: attrs:
    callPackage ../applications/editors/kakoune/wrapper.nix (attrs // { inherit kakoune; })

```
