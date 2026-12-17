+++
name = "nix-lib-licenses-containslicenses"
description = "lib.licenses.containsLicenses -- Check whether any of the given licenses is required in the license expression."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-containslicenses"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.containsLicenses

source: https://noogle.dev/f/lib/licenses/containsLicenses/ (fetched 2026-12-08T03:37:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

### containsLicenses

## lib.licenses.containsLicenses

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Check whether any of the given licenses is required in the license expression.

### Inputs

`licenses`

List of licenses which are tested

`license`

License expression which should be evaluated

### Type

```
containsLicenses :: [AttrSet] -> AttrSet -> Bool

```

### Example

### `lib.licenses.containsLicenses` usage example

```
containsLicenses [ lib.licenses.asl20 ] (with lib.licenses; (AND [ ncsa (WITH asl20 llvm-exception) ]))
=> true

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
containsLicenses = licenses: evaluateProperty (x: elem x licenses) false;

```
