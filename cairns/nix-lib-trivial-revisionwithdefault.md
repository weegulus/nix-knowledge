+++
name = "nix-lib-trivial-revisionwithdefault"
description = "lib.trivial.revisionWithDefault -- Attempts to return the the current revision of nixpkgs and returns the supplied default value otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-revisionwithdefault"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.revisionWithDefault

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:534` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/trivial/revisionWithDefault/

Attempts to return the the current revision of nixpkgs and
returns the supplied default value otherwise.

# Inputs

`default`

: Default value to return if revision can not be determined

# Type

```
revisionWithDefault :: String -> String
```
