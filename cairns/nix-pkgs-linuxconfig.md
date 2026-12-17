+++
name = "nix-pkgs-linuxconfig"
description = "pkgs.linuxConfig -- Derive one of the default .config files Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-linuxconfig"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.linuxConfig

source: https://noogle.dev/f/pkgs/linuxConfig/ (fetched 2026-12-08T04:05:57Z, noogle's nixpkgs master, not the pin this reference was generated from)

### linuxConfig

## pkgs.linuxConfig

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Derive one of the default .config files

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
linuxConfig =
    {
      src,
      kernelPatches ? [ ],
      version ? (builtins.parseDrvName src.name).version,
      makeTarget ? "defconfig",
      name ? "kernel.config",
    }:
    stdenvNoCC.mkDerivation {
      inherit name src;
      depsBuildBuild = [
        buildPackages.stdenv.cc
      ]
      ++ lib.optionals (lib.versionAtLeast version "4.16") [
        buildPackages.bison
        buildPackages.flex
      ];
      patches = map (p: p.patch) kernelPatches; # Patches may include new configs.
      postPatch = ''
        patchShebangs scripts/
      '';
      buildPhase = ''
        set -x
        make \
          ARCH=${stdenv.hostPlatform.linuxArch} \
          HOSTCC=${buildPackages.stdenv.cc.targetPrefix}gcc \
          ${makeTarget}
      '';
      installPhase = ''
        cp .config $out
      '';
    };

```
