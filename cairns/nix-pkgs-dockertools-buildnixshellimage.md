+++
name = "nix-pkgs-dockertools-buildnixshellimage"
description = "pkgs.dockerTools.buildNixShellImage -- Tests: nixos/tests/docker-tools-nix-shell.nix Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dockertools-buildnixshellimage"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dockerTools.buildNixShellImage

source: https://noogle.dev/f/pkgs/dockerTools/buildNixShellImage/ (fetched 2026-12-08T03:59:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

### buildNixShellImage

## pkgs.dockerTools.buildNixShellImage

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Tests: nixos/tests/docker-tools-nix-shell.nix

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
buildNixShellImage =
    {
      drv,
      compressor ? "gz",
      ...
    }@args:
    let
      stream = streamNixShellImage (removeAttrs args [ "compressor" ]);
      compress = compressorForImage compressor drv.name;
    in
    runCommand "${drv.name}-env.tar${compress.ext}" {
      inherit (stream) imageName;
      passthru = { inherit (stream) imageTag; };
      nativeBuildInputs = compress.nativeInputs;
    } "${stream} | ${compress.compress} > $out";

```
