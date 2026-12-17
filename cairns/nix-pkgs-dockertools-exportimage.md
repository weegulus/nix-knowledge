+++
name = "nix-pkgs-dockertools-exportimage"
description = "pkgs.dockerTools.exportImage -- exportImage pkgs.dockerTools.exportImage Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dockertools-exportimage"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dockerTools.exportImage

source: https://noogle.dev/f/pkgs/dockerTools/exportImage/ (fetched 2026-12-08T03:59:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

### exportImage

## pkgs.dockerTools.exportImage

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
{
      name ? fromImage.name,
      fromImage,
      fromImageName ? null,
      fromImageTag ? null,
      diskSize ? 1024,
    }:
    runWithOverlay {
      inherit
        name
        fromImage
        fromImageName
        fromImageTag
        diskSize
        ;

      postMount = ''
        echo "Packing raw image..."
        mkdir -p $out
        tar -C mnt --hard-dereference --sort=name --mtime="@$SOURCE_DATE_EPOCH" -cf $out/layer.tar .
      '';

      postUmount = ''
        mv $out/layer.tar .
        rm -rf $out
        mv layer.tar $out
      '';
    }

```
