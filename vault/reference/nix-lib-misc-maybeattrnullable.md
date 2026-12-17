---
source: cairns/nix-lib-misc-maybeattrnullable.md
tags: [nix-ref-generated, nix-ref-lib, lib-misc-maybeattrnullable, lib-maybeattr, lib-maybeattrnullable, lib-misc-maybeattr]
type: reference
status: active
verified: 2026-12-08
---

> lib.misc.maybeAttrNullable -- shortcut for attrByPath ["name"] default attrs Noogle detected Aliases - lib.maybeAttr - lib.maybeAttrNullable - lib.misc.maybeAttr Implementation The following is the current implementation of thi...

# lib.misc.maybeAttrNullable

source: https://noogle.dev/f/lib/misc/maybeAttrNullable/ (fetched 2026-12-08T03:41:16Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.maybeAttr`, `lib.maybeAttrNullable`, `lib.misc.maybeAttr`

### maybeAttrNullable

## lib.misc.maybeAttrNullable

Docs pulled from | This Revision | 16 minutes ago

Deprecated

##### Nixpkgs manual

shortcut for attrByPath ["name"] default attrs

##### Noogle detected

### Aliases

- lib.maybeAttr
- lib.maybeAttrNullable
- lib.misc.maybeAttr

### Implementation

The following is the current implementation of this function.

```
maybeAttr =
    name: default: attrs:
    attrs.${name} or default;

```

## Related cairns

- [[nix-reference]]
