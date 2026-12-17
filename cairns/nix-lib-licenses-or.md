+++
name = "nix-lib-licenses-or"
description = "lib.licenses.OR -- This should be used when there is a choice of which license expression to use."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-or"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.OR

source: https://noogle.dev/f/lib/licenses/OR/ (fetched 2026-12-08T03:37:20Z, noogle's nixpkgs master, not the pin this reference was generated from)

### OR

## lib.licenses.OR

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

This should be used when there is a choice of which license expression to use. This is a disjunctive binary "OR" operator.

### Inputs

`licenses`

Possible licenses to choose from

### Type

```
OR :: [AttrSet] -> AttrSet

```

### Example

### `lib.licenses.OR` usage example

```
OR [ lib.licenses.mit lib.licenses.asl20 ]
=> { licenseType = "compound"; operator = "OR"; licenses = [ lib.licenses.mit lib.licenses.asl20 ] };

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
OR = licenses: {
    licenseType = "compound";
    operator = "OR";
    inherit licenses;
  };

```
