+++
name = "nix-lib-licenses-with"
description = "lib.licenses.WITH -- Create a license in which an exception has been applied, equivalent to the SPDX `WITH` modifier."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-with"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.WITH

source: https://noogle.dev/f/lib/licenses/WITH/ (fetched 2026-12-08T03:37:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

### WITH

## lib.licenses.WITH

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Create a license in which an exception has been applied, equivalent to the SPDX `WITH` modifier.

### Inputs

`license`

License to which the exception applies

`exception`

Exception to apply

### Type

```
WITH :: AttrSet -> AttrSet -> AttrSet

```

### Example

### `lib.licenses.WITH` usage example

```
WITH lib.licenses.lgpl21Only lib.licenses.ocamlLgplLinkingException
=> { licenseType = "exception"; operator = "WITH"; license = lib.licenses.lgpl21Only; exception = lib.licenses.ocamlLgplLinkingException; };

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
WITH = license: exception: {
    licenseType = "exception";
    operator = "WITH";
    inherit license exception;
  };

```
