---
source: cairns/nix-lib-systems-systemtoattrs.md
tags: [nix-ref-generated, nix-ref-lib, lib-systems-systemtoattrs]
type: reference
status: active
verified: 2026-12-08
---

> lib.systems.systemToAttrs -- attrset.

# lib.systems.systemToAttrs

source: https://noogle.dev/f/lib/systems/systemToAttrs/ (fetched 2026-12-08T03:51:48Z, noogle's nixpkgs master, not the pin this reference was generated from)

### systemToAttrs

## lib.systems.systemToAttrs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

attrset.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
systemToAttrs =
    systemOrArgs: if isAttrs systemOrArgs then systemOrArgs else { system = systemOrArgs; };

```

## Related cairns

- [[nix-reference]]
