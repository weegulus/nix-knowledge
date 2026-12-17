---
source: cairns/nixpkgs-man-stdenv-meta-broken.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-meta-broken

> nixpkgs manual, stdenv/meta.chapter.md: `broken` -- If set to `true`, the package is marked as "broken", meaning that it won’t show up in search.nixos.org, and cannot be built or installed unless explicitly al...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/meta.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-meta-broken

### `broken` {#var-meta-broken}

If set to `true`, the package is marked as "broken", meaning that it won’t show up in [search.nixos.org](https://search.nixos.org/packages), and cannot be built or installed unless [explicitly allowed](#sec-allow-broken).
Such unconditionally-broken packages should be removed from Nixpkgs eventually unless they are fixed.

The value of this attribute can depend on a package's arguments, including `stdenv`.
This means that `broken` can be used to express constraints, for example:

- Does not cross compile

  ```nix
  { meta.broken = !(stdenv.buildPlatform.canExecute stdenv.hostPlatform); }
  ```

- Broken if all of a certain set of its dependencies are broken

  ```nix
  {
    meta.broken = lib.all (
      map (p: p.meta.broken) [
        glibc
        musl
      ]
    );
  }
  ```

This makes `broken` strictly more powerful than `meta.badPlatforms`.
However `meta.availableOn` currently examines only `meta.platforms` and `meta.badPlatforms`, so `meta.broken` does not influence the default values for optional dependencies.

Underneath, `meta.broken = true;` is the same as
```nix
{
  meta.problems.broken.message = "This package is broken.";
}
```

By specifying this manually, the error message can be customised.

## Related cairns

- [[nix-reference]]
