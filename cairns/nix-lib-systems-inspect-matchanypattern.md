+++
name = "nix-lib-systems-inspect-matchanypattern"
description = "lib.systems.inspect.matchAnyPattern -- matchAnyPattern lib.systems.inspect.matchAnyPattern Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-inspect-matchanypattern"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.inspect.matchAnyPattern

source: https://noogle.dev/f/lib/systems/inspect/matchAnyPattern/ (fetched 2026-12-08T03:49:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### matchAnyPattern

## lib.systems.inspect.matchAnyPattern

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
pattern:
    if isList pattern then
      let
        cachedPatterns = map matchPattern pattern;
      in
      attrs: any (pattern: pattern attrs) cachedPatterns
    else
      matchPattern pattern

```
