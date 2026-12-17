+++
name = "nix-pkgs-resolvemirrorurls"
description = "pkgs.resolveMirrorURLs -- resolveMirrorURLs pkgs.resolveMirrorURLs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-resolvemirrorurls"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.resolveMirrorURLs

source: https://noogle.dev/f/pkgs/resolveMirrorURLs/ (fetched 2026-12-08T04:08:30Z, noogle's nixpkgs master, not the pin this reference was generated from)

### resolveMirrorURLs

## pkgs.resolveMirrorURLs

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
{ url }:
    fetchurl {
      showURLs = true;
      inherit url;
    }

```
