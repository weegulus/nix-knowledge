+++
name = "nix-lib-flakes-parseflakeref"
description = "lib.flakes.parseFlakeRef -- parseFlakeRef lib.flakes.parseFlakeRef Primop Experimental Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments flake-ref Parse a flake reference, and return its exploded..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-flakes-parseflakeref", "builtins-parseflakeref", "lib-parseflakeref"]
related = ["nix-reference", "nix-builtin-parseflakeref"]
status = "active"
verified = "2026-12-08"
+++

# lib.flakes.parseFlakeRef

source: https://noogle.dev/f/lib/flakes/parseFlakeRef/ (fetched 2026-12-08T03:34:15Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.parseFlakeRef`, `lib.parseFlakeRef`

### parseFlakeRef

## lib.flakes.parseFlakeRef

Primop

Experimental

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

flake-ref

Parse a flake reference, and return its exploded form.

For example:

```
builtins.parseFlakeRef "github:NixOS/nixpkgs/23.05?dir=lib"

```

evaluates to:

```
{ dir = "lib"; owner = "NixOS"; ref = "23.05"; repo = "nixpkgs"; type = "github"; }

```

##### Noogle detected

### Aliases

- builtins.parseFlakeRef
- lib.parseFlakeRef

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

### Implementation

The following is the current implementation of this function.

```
parseFlakeRef

```
