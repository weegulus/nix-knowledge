+++
name = "nix-lib-licenses-and"
description = "lib.licenses.AND -- Create a compound license where the user needs to follow both licenses, equivalent to the SPDX `AND` modifier."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-and"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.AND

source: https://noogle.dev/f/lib/licenses/AND/ (fetched 2026-12-08T03:37:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

### AND

## lib.licenses.AND

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a compound license where the user needs to follow both licenses, equivalent to the SPDX `AND` modifier.

### Inputs

`licenses`

Licenses required to use

### Type

```
AND :: [AttrsSet] -> AttrSet

```

### Example

### `lib.licenses.AND` usage example

```
AND [ lib.licenses.mit lib.licenses.asl20 ]
=> { licenseType = "compound"; operator = "AND"; licenses = [ lib.licenses.mit lib.licenses.asl20 ] };

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
AND = licenses: {
    licenseType = "compound";
    operator = "AND";
    inherit licenses;
  };

```
