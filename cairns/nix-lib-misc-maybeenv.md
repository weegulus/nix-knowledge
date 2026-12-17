+++
name = "nix-lib-misc-maybeenv"
description = "lib.misc.maybeEnv -- returns default if env var is not set Noogle detected Aliases - lib.maybeEnv Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-misc-maybeenv", "lib-maybeenv"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.misc.maybeEnv

source: https://noogle.dev/f/lib/misc/maybeEnv/ (fetched 2026-12-08T03:41:18Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.maybeEnv`

### maybeEnv

## lib.misc.maybeEnv

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

returns default if env var is not set

##### Noogle detected

### Aliases

- lib.maybeEnv

### Implementation

The following is the current implementation of this function.

```
maybeEnv =
    name: default:
    let
      value = builtins.getEnv name;
    in
    if value == "" then default else value;

```
