+++
name = "nix-pkgs-fetchdarcs"
description = "pkgs.fetchdarcs -- fetchdarcs pkgs.fetchdarcs Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchdarcs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchdarcs

source: https://noogle.dev/f/pkgs/fetchdarcs/ (fetched 2026-12-08T04:03:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchdarcs

## pkgs.fetchdarcs

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
      # Repository to fetch
      url,
      # Additional list of repositories specifying alternative download
      # location to be tried in order, if the prior repository failed to fetch.
      mirrors ? [ ],
      rev ? null,
      context ? null,
      outputHash ? lib.fakeHash,
      outputHashAlgo ? null,
      name ? "fetchdarcs",
    }:

    stdenvNoCC.mkDerivation {
      builder = ./builder.sh;
      nativeBuildInputs = [
        cacert
        darcs
      ];

      strictDeps = true;
      __structuredAttrs = true;

      inherit outputHash outputHashAlgo;
      outputHashMode = "recursive";

      inherit
        rev
        context
        name
        ;

      repositories = [ url ] ++ mirrors;
    }

```
