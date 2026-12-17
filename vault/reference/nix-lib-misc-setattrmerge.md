---
source: cairns/nix-lib-misc-setattrmerge.md
tags: [nix-ref-generated, nix-ref-lib, lib-misc-setattrmerge, lib-setattrmerge]
type: reference
status: active
verified: 2026-12-08
---

> lib.misc.setAttrMerge -- setAttrMerge "a" [] { } (x: x ++ [3]) -> { a = [ 3]; } Noogle detected Aliases - lib.setAttrMerge Implementation The following is the current implementation of this function.

# lib.misc.setAttrMerge

source: https://noogle.dev/f/lib/misc/setAttrMerge/ (fetched 2026-12-08T03:41:50Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.setAttrMerge`

### setAttrMerge

## lib.misc.setAttrMerge

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

setAttrMerge "a" [] { } (x: x ++ [3]) -> { a = [ 3]; }

##### Noogle detected

### Aliases

- lib.setAttrMerge

### Implementation

The following is the current implementation of this function.

```
setAttrMerge =
    name: default: attrs: f:
    setAttr attrs name (f (maybeAttr name default attrs));

```

## Related cairns

- [[nix-reference]]
