+++
name = "nix-lib-licenses-isredistributable"
description = "lib.licenses.isRedistributable -- Check whether a license expression is redistributable."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-licenses-isredistributable", "lib-licenses-isfree"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.licenses.isRedistributable

source: https://noogle.dev/f/lib/licenses/isRedistributable/ (fetched 2026-12-08T03:37:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.licenses.isFree`

### isRedistributable

## lib.licenses.isRedistributable

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Check whether a license expression is redistributable.

### Inputs

`license`

License expression which should be evaluated

### Type

```
isRedistributable :: AttrSet -> Bool

```

### Example

### `lib.licenses.isRedistributable` usage example

```
isRedistributable (with lib.licenses; (AND [ ncsa (WITH asl20 llvm-exception) ]))
=> true

```

##### Noogle detected

### Aliases

- lib.licenses.isFree

### Implementation

The following is the current implementation of this function.

```
license:
    if license.licenseType == "simple" then license.${name} else evaluateComplexProperty license

```
