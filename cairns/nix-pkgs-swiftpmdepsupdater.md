+++
name = "nix-pkgs-swiftpmdepsupdater"
description = "pkgs.swiftpmDepsUpdater -- swiftpmDepsUpdater pkgs.swiftpmDepsUpdater Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-swiftpmdepsupdater"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.swiftpmDepsUpdater

source: https://noogle.dev/f/pkgs/swiftpmDepsUpdater/ (fetched 2026-12-08T04:09:41Z, noogle's nixpkgs master, not the pin this reference was generated from)

### swiftpmDepsUpdater

## pkgs.swiftpmDepsUpdater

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
          sourceRoot ? "source",
          # Some packages do not provide `Package.resolved`. If true, one will be generated and saved next to the package.
          resolveSwiftPackage ? false,
        }:
        {
          name = "swiftpm-deps-updater";
          command = [
            updateScript
            resolveSwiftPackage
            sourceRoot
          ];
          supportedFeatures = [ "silent" ];
        }

```
