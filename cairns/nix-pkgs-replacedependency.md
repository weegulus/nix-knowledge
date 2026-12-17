+++
name = "nix-pkgs-replacedependency"
description = "pkgs.replaceDependency -- replaceDependency pkgs.replaceDependency Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-replacedependency"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.replaceDependency

source: https://noogle.dev/f/pkgs/replaceDependency/ (fetched 2026-12-08T04:08:22Z, noogle's nixpkgs master, not the pin this reference was generated from)

### replaceDependency

## pkgs.replaceDependency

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
      drv,
      oldDependency,
      newDependency,
      verbose ? true,
    }:
    replaceDependencies {
      inherit drv verbose;
      replacements = [
        {
          inherit oldDependency newDependency;
        }
      ];
      # When newDependency depends on drv, instead of causing infinite recursion, keep it as is.
      cutoffPackages = [ newDependency ];
    }

```
