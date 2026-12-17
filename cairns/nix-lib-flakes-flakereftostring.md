+++
name = "nix-lib-flakes-flakereftostring"
description = "lib.flakes.flakeRefToString -- flakeRefToString lib.flakes.flakeRefToString Primop Experimental Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments attrs Convert a flake reference from attribute set fo..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-flakes-flakereftostring", "builtins-flakereftostring", "lib-flakereftostring"]
related = ["nix-reference", "nix-builtin-flakereftostring"]
status = "active"
verified = "2026-12-08"
+++

# lib.flakes.flakeRefToString

source: https://noogle.dev/f/lib/flakes/flakeRefToString/ (fetched 2026-12-08T03:34:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.flakeRefToString`, `lib.flakeRefToString`

### flakeRefToString

## lib.flakes.flakeRefToString

Primop

Experimental

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

attrs

Convert a flake reference from attribute set format to URL format.

For example:

```
builtins.flakeRefToString {
  dir = "lib"; owner = "NixOS"; ref = "23.05"; repo = "nixpkgs"; type = "github";
}

```

evaluates to

```
"github:NixOS/nixpkgs/23.05?dir=lib"

```

##### Noogle detected

### Aliases

- builtins.flakeRefToString
- lib.flakeRefToString

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

### Implementation

The following is the current implementation of this function.

```
flakeRefToString

```
