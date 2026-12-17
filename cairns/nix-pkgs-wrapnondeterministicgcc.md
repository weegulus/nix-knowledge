+++
name = "nix-pkgs-wrapnondeterministicgcc"
description = "pkgs.wrapNonDeterministicGcc -- wrapNonDeterministicGcc pkgs.wrapNonDeterministicGcc Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-wrapnondeterministicgcc"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.wrapNonDeterministicGcc

source: https://noogle.dev/f/pkgs/wrapNonDeterministicGcc/ (fetched 2026-12-08T04:12:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

### wrapNonDeterministicGcc

## pkgs.wrapNonDeterministicGcc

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
stdenv: ccWrapper:
    if ccWrapper.isGNU then
      ccWrapper.override (prev: {
        cc = prev.cc.override {
          reproducibleBuild = false;
          profiledCompiler = with stdenv.hostPlatform; (!isDarwin && isx86);
        };
      })
    else
      ccWrapper

```
