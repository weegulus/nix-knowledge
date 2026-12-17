---
source: cairns/nix-lib-systems-architectures-canexecute.md
tags: [nix-ref-generated, nix-ref-lib, lib-systems-architectures-canexecute]
type: reference
status: active
verified: 2026-12-08
---

> lib.systems.architectures.canExecute -- Check whether one GCC architecture can execute the other.

# lib.systems.architectures.canExecute

source: https://noogle.dev/f/lib/systems/architectures/canExecute/ (fetched 2026-12-08T03:49:10Z, noogle's nixpkgs master, not the pin this reference was generated from)

### canExecute

## lib.systems.architectures.canExecute

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Check whether one GCC architecture can execute the other.

### Inputs

`arch1`

GCC architecture in string

`arch2`

GCC architecture in string

### Type

```
canExecute :: String -> String -> Bool

```

### Examples

### `lib.systems.architectures.canExecute` usage example

```
canExecute "x86-64" "x86-64-v3"
=> false
canExecute "x86-64-v3" "x86-64"
=> true
canExecute "x86-64" "x86-64"
=> true

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
canExecute = arch1: arch2: arch1 == arch2 || hasInferior arch1 arch2;

```

## Related cairns

- [[nix-reference]]
