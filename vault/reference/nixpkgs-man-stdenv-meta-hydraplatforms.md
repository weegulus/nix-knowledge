---
source: cairns/nixpkgs-man-stdenv-meta-hydraplatforms.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-meta-hydraplatforms

> nixpkgs manual, stdenv/meta.chapter.md: `hydraPlatforms` -- The list of Nix platform types for which the Hydra instance at `hydra.nixos.org` will build the package.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/meta.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-meta-hydraPlatforms

### `hydraPlatforms` {#var-meta-hydraPlatforms}

The list of Nix platform types for which the [Hydra](https://github.com/nixos/hydra) [instance at `hydra.nixos.org`](https://nixos.org/hydra) will build the package. (Hydra is the Nix-based continuous build system.) It defaults to the value of `meta.platforms`. Thus, the only reason to set `meta.hydraPlatforms` is if you want `hydra.nixos.org` to build the package on a subset of `meta.platforms`, or not at all, e.g.

```nix
{
  meta.platforms = lib.platforms.linux;
  meta.hydraPlatforms = [ ];
}
```

Note that this does not affect whether reverse dependencies of the package are built on Hydra.

## Related cairns

- [[nix-reference]]
