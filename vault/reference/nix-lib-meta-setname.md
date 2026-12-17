---
source: cairns/nix-lib-meta-setname.md
tags: [nix-ref-generated, nix-ref-lib, lib-meta-setname, lib-setname]
type: reference
status: active
verified: 2026-12-08
---

> lib.meta.setName -- Change the symbolic name of a derivation.

# lib.meta.setName

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:105` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.setName`

noogle: https://noogle.dev/f/lib/meta/setName/

Change the [symbolic name of a derivation](https://nixos.org/manual/nix/stable/language/derivations.html#attr-name).

:::{.warning}
Dependent derivations will be rebuilt when the symbolic name is changed.
:::

# Inputs

`name`

: 1\. Function argument

`drv`

: 2\. Function argument

# Type

```
setName :: String -> Derivation -> Derivation
```

## Related cairns

- [[nix-reference]]
