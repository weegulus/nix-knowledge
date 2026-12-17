+++
name = "nix-lib-licenses-plus"
description = "lib.licenses.PLUS -- Create a licenses which can be upgraded to any later version of itself, equivalent to the SPDX `+` modifier."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-plus"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.PLUS

source: https://noogle.dev/f/lib/licenses/PLUS/ (fetched 2026-12-08T03:37:21Z, noogle's nixpkgs master, not the pin this reference was generated from)

### PLUS

## lib.licenses.PLUS

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a licenses which can be upgraded to any later version of itself, equivalent to the SPDX `+` modifier. For GPL licenses, do not use the PLUS modifier: use the "-or-later" license (ex. `lib.licenses.gpl3Plus`).

### Inputs

`license`

License to which apply an exception

### Type

```
PLUS :: AttrSet -> AttrSet

```

### Example

### `lib.licenses.PLUS` usage example

```
PLUS lib.licenses.eupl11
=> { licenseType = "plus"; operator = "+"; license = lib.licenses.eupl11; };

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
PLUS = license: {
    licenseType = "plus";
    operator = "+";
    inherit license;
  };

```
