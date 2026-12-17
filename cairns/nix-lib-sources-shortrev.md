+++
name = "nix-lib-sources-shortrev"
description = "lib.sources.shortRev -- Given a package revision (like \"refs/tags/v12.0\"), produce a short revision (\"12.0\")."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-sources-shortrev"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.sources.shortRev

source: https://noogle.dev/f/lib/sources/shortRev/ (fetched 2026-12-08T03:46:22Z, noogle's nixpkgs master, not the pin this reference was generated from)

### shortRev

## lib.sources.shortRev

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Given a package revision (like "refs/tags/v12.0"), produce a short revision ("12.0").

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
shortRev =
    rev:
    let
      baseRev = baseNameOf (toString rev);
      matchHash = match "[a-f0-9]+" baseRev;
      matchVer = match "([A-Za-z]+[-_. ]?)*(v)?([0-9.]+.*)" baseRev;
    in
    if matchHash != null then
      substring 0 7 baseRev
    else if matchVer != null then
      last matchVer
    else
      baseRev;

```
