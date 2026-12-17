---
source: cairns/nix-lib-modules-mkif.md
tags: [nix-ref-generated, nix-ref-lib, lib-modules-mkif, lib-mkif]
type: reference
status: active
verified: 2026-12-08
---

> lib.modules.mkIf -- Properties.

# lib.modules.mkIf

source: https://noogle.dev/f/lib/modules/mkIf/ (fetched 2026-12-08T03:43:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mkIf`

### mkIf

## lib.modules.mkIf

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Properties.

### Inputs

`condition`

1. Function argument

`content`

2. Function argument

##### Noogle detected

### Aliases

- lib.mkIf

### Implementation

The following is the current implementation of this function.

```
mkIf = condition: content: {
    _type = "if";
    inherit condition content;
  };

```

## Related cairns

- [[nix-reference]]
