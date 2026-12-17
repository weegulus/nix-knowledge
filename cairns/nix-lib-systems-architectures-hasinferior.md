+++
name = "nix-lib-systems-architectures-hasinferior"
description = "lib.systems.architectures.hasInferior -- Check whether one GCC architecture has the the other inferior architecture."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-architectures-hasinferior"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.architectures.hasInferior

source: https://noogle.dev/f/lib/systems/architectures/hasInferior/ (fetched 2026-12-08T03:49:11Z, noogle's nixpkgs master, not the pin this reference was generated from)

### hasInferior

## lib.systems.architectures.hasInferior

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Check whether one GCC architecture has the the other inferior architecture.

### Inputs

`arch1`

GCC architecture in string

`arch2`

GCC architecture in string

### Type

```
hasInferior :: String -> String -> Bool

```

### Examples

### `lib.systems.architectures.hasInferior` usage example

```
hasInferior "x86-64-v3" "x86-64"
=> true
hasInferior "x86-64" "x86-64-v3"
=> false
hasInferior "x86-64" "x86-64"
=> false

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
hasInferior = arch1: arch2: inferiors ? ${arch1} && lib.elem arch2 inferiors.${arch1};

```
