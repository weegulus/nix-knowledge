+++
name = "nix-pkgs-fetchpypi"
description = "pkgs.fetchPypi -- fetchPypi pkgs.fetchPypi Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchpypi"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchPypi

source: https://noogle.dev/f/pkgs/fetchPypi/ (fetched 2026-12-08T04:03:02Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchPypi

## pkgs.fetchPypi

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
    format ? "setuptools",
    sha256 ? "",
    hash ? "",
    pname,
    version,
    ...
  }@attrs:
  let
    url = computeUrl (
      removeAttrs attrs [
        "sha256"
        "hash"
      ]
    );
    meta = {
      identifiers.purlParts = {
        type = "pypi";
        # https://github.com/package-url/purl-spec/blob/main/types/pypi-definition.json
        spec = "${normalizePypiName pname}@${version}";
      };
    };
  in
  fetchurl {
    inherit
      url
      sha256
      hash
      meta
      ;
  }

```
