+++
name = "nix-lib-licenses-evaluateproperty"
description = "lib.licenses.evaluateProperty -- Evaluate a license expression for a given predicate."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-evaluateproperty"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.evaluateProperty

source: https://noogle.dev/f/lib/licenses/evaluateProperty/ (fetched 2026-12-08T03:37:27Z, noogle's nixpkgs master, not the pin this reference was generated from)

### evaluateProperty

## lib.licenses.evaluateProperty

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Evaluate a license expression for a given predicate.

### Inputs

`predicate`

Predicate which should get used for checking licenses

`permissive`

Whether to apply checks permissive or reciprocal

`license`

License expression which should be evaluated

### Type

```
evaluateProperty :: (a -> Bool) -> Bool -> { [String] :: a } -> Bool

```

### Example

### `lib.licenses.evaluateProperty usage example`

```
evaluateProperty (x: x.free) true (with lib.licenses; AND [ ncsa (WITH asl20 llvm-exception) ])
=> true

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
evaluateProperty =
    predicate: permissive:
    let
      OR = if permissive then any else all;
      AND = if permissive then all else any;
      evaluateComplexProperty = handleComplexProperty (evaluateProperty predicate permissive) AND OR;
    in
    license:
    if license.licenseType == "simple" then predicate license else evaluateComplexProperty license;

```
