+++
name = "nix-lib-systems-inspect-patternlogicaland"
description = "lib.systems.inspect.patternLogicalAnd -- Since a pattern is a list-of-disjuncts, this needs to Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-inspect-patternlogicaland"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.inspect.patternLogicalAnd

source: https://noogle.dev/f/lib/systems/inspect/patternLogicalAnd/ (fetched 2026-12-08T03:49:34Z, noogle's nixpkgs master, not the pin this reference was generated from)

### patternLogicalAnd

## lib.systems.inspect.patternLogicalAnd

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Since a pattern is a list-of-disjuncts, this needs to

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
patternLogicalAnd =
    pat1_: pat2_:
    let
      # patterns can be either a list or a (bare) singleton; turn
      # them into singletons for uniform handling
      pat1 = toList pat1_;
      pat2 = toList pat2_;
    in
    concatMap (
      attr1:
      map (
        attr2:
        recursiveUpdateUntil (
          path: subattr1: subattr2:
          if (builtins.intersectAttrs subattr1 subattr2) == { } || subattr1 == subattr2 then
            true
          else
            throw ''
              pattern conflict at path ${toString path}:
                ${toJSON subattr1}
                ${toJSON subattr2}
            ''
        ) attr1 attr2
      ) pat2
    ) pat1;

```
