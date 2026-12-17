+++
name = "nix-pkgs-vmtools-extractmtdfs"
description = "pkgs.vmTools.extractMTDfs -- extractMTDfs pkgs.vmTools.extractMTDfs Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-extractmtdfs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.extractMTDfs

source: https://noogle.dev/f/pkgs/vmTools/extractMTDfs/ (fetched 2026-12-08T04:11:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

### extractMTDfs

## pkgs.vmTools.extractMTDfs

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
      file,
      fs ? null,
    }:
    runInLinuxVM (
      stdenv.mkDerivation {
        name = "extract-file-mtd";
        buildInputs = [
          util-linux
          mtdutils
        ];
        buildCommand = ''
          ln -s ${kernelModules}/lib /lib
          ${kmod}/bin/modprobe mtd
          ${kmod}/bin/modprobe mtdram total_size=131072
          ${kmod}/bin/modprobe mtdblock
          ${kmod}/bin/modprobe jffs2

          mkdir -p $out
          mkdir -p tmp

          dd if=${file} of=/dev/mtd0
          mount ${lib.optionalString (fs != null) "-t ${fs} "}/dev/mtdblock0 tmp

          cp -R tmp/. $out/
        '';
      }
    )

```
