---
source: cairns/nix-lib-misc-nvs.md
tags: [nix-ref-generated, nix-ref-lib, lib-misc-nvs, lib-nvs]
type: reference
status: active
verified: 2026-12-08
---

> lib.misc.nvs -- attribute set containing one attribute Noogle detected Aliases - lib.nvs Implementation The following is the current implementation of this function.

# lib.misc.nvs

source: https://noogle.dev/f/lib/misc/nvs/ (fetched 2026-12-08T03:41:47Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.nvs`

### nvs

## lib.misc.nvs

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

attribute set containing one attribute

##### Noogle detected

### Aliases

- lib.nvs

### Implementation

The following is the current implementation of this function.

```
nvs = name: value: listToAttrs [ (nameValuePair name value) ];

```

## Related cairns

- [[nix-reference]]
