---
source: cairns/nix-man-store-store-path-store-path.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-path-store-path

> nix 2.35.6+jobserver (live) manual, store/store-path.md: Store Path -- A store path is the pair of a store directory path and a [store path base name].

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-path.md`
url: https://nix.dev/manual/nix/latest/store/store-path.html

## Store Path

A store path is the pair of a store directory path and a [store path base name].
It is rendered to a file system path as the concatenation of

- [Store directory path] (typically `/nix/store`)
- Path separator (`/`)
- The [store path base name]

> **Example**
>
> ```
>   /nix/store/q06x3jll2yfzckz2bzqak089p43ixkkq-firefox-33.1
>   |--------| |------------------------------| |----------|
> store directory            digest                 name
> ```

When we have fixed a given store, or given store directory path (that all the stores in use share), the abstract syntax for store paths and the abstract syntax for store path base names coincide: the store directory path is known from context, so only the other two fields vary from one store path to the next.

## Related cairns

- [[nix-reference]]
