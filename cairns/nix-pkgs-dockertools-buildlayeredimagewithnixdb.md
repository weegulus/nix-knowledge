+++
name = "nix-pkgs-dockertools-buildlayeredimagewithnixdb"
description = "pkgs.dockerTools.buildLayeredImageWithNixDb -- buildLayeredImageWithNixDb pkgs.dockerTools.buildLayeredImageWithNixDb Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dockertools-buildlayeredimagewithnixdb"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dockerTools.buildLayeredImageWithNixDb

source: https://noogle.dev/f/pkgs/dockerTools/buildLayeredImageWithNixDb/ (fetched 2026-12-08T03:59:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildLayeredImageWithNixDb

## pkgs.dockerTools.buildLayeredImageWithNixDb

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
args: buildLayeredImage (args // { includeNixDB = true; })

```
