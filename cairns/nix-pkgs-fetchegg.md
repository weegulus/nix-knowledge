+++
name = "nix-pkgs-fetchegg"
description = "pkgs.fetchegg -- fetchegg pkgs.fetchegg Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchegg"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchegg

source: https://noogle.dev/f/pkgs/fetchegg/ (fetched 2026-12-08T04:03:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchegg

## pkgs.fetchegg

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
          pname,
          version,
          sha256,
          ...
        }:
        fetchurl {
          inherit sha256;
          url = "https://code.call-cc.org/egg-tarballs/${majorVersion}/${pname}/${pname}-${version}.tar.gz";
        }

```
