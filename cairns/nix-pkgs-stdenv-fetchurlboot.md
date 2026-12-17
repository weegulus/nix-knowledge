+++
name = "nix-pkgs-stdenv-fetchurlboot"
description = "pkgs.stdenv.fetchurlBoot -- fetchurlBoot pkgs.stdenv.fetchurlBoot Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-stdenv-fetchurlboot"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.stdenv.fetchurlBoot

source: https://noogle.dev/f/pkgs/stdenv/fetchurlBoot/ (fetched 2026-12-08T04:09:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchurlBoot

## pkgs.stdenv.fetchurlBoot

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
  url ? head urls,
  urls ? [ ],
  sha256 ? "",
  hash ? "",
  name ? baseNameOf (toString url),
}:

# assert exactly one hash is set
assert hash != "" || sha256 != "";
assert hash != "" -> sha256 == "";

import <nix/fetchurl.nix> {
  inherit
    system
    hash
    sha256
    name
    ;

  url =
    let
      url_ = handleUrl url;
      m = matchMirror url_;
    in
    if m == null then url_ else mirrors.${head m} + (elemAt m 1);
}

```
