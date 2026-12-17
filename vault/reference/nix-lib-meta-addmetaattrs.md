---
source: cairns/nix-lib-meta-addmetaattrs.md
tags: [nix-ref-generated, nix-ref-lib, lib-meta-addmetaattrs, lib-addmetaattrs]
type: reference
status: active
verified: 2026-12-08
---

> lib.meta.addMetaAttrs -- Add to or override the meta attributes of the given derivation.

# lib.meta.addMetaAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:56` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.addMetaAttrs`

noogle: https://noogle.dev/f/lib/meta/addMetaAttrs/

Add to or override the meta attributes of the given
derivation.

# Inputs

`newAttrs`

: 1\. Function argument

`drv`

: 2\. Function argument

# Type

```
addMetaAttrs :: AttrSet -> Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.meta.addMetaAttrs` usage example

```nix
addMetaAttrs {description = "Bla blah";} somePkg
```

:::

## Related cairns

- [[nix-reference]]
