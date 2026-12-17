+++
name = "nix-pkgs-vmtools-createemptyimage"
description = "pkgs.vmTools.createEmptyImage -- A bash script fragment that produces a disk image at `destination`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-createemptyimage"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.createEmptyImage

source: https://noogle.dev/f/pkgs/vmTools/createEmptyImage/ (fetched 2026-12-08T04:10:36Z, noogle's nixpkgs master, not the pin this reference was generated from)

### createEmptyImage

## pkgs.vmTools.createEmptyImage

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

A bash script fragment that produces a disk image at `destination`.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
createEmptyImage =
    {
      # Disk image size in MiB (1024*1024 bytes)
      size,
      # Name that will be written to ${destination}/nix-support/full-name
      fullName,
      # Where to write the image files, defaulting to $out
      destination ? "$out",
    }:
    ''
      mkdir -p ${destination}
      diskImage=${destination}/disk-image.qcow2
      ${qemu}/bin/qemu-img create -f qcow2 $diskImage "${toString size}M"

      mkdir ${destination}/nix-support
      echo "${fullName}" > ${destination}/nix-support/full-name
    '';

```
