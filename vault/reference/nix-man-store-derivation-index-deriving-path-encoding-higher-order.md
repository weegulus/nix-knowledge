---
source: cairns/nix-man-store-derivation-index-deriving-path-encoding-higher-order.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-index-deriving-path-encoding-higher-order

> nix 2.35.6+jobserver (live) manual, store/derivation/index.md: Encoding -- The encoding is adjusted in the natural way, encoding the `drv` field recursively using the same deriving path encoding.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/index.md`
url: https://nix.dev/manual/nix/latest/store/derivation/index.html#deriving-path-encoding-higher-order

### Encoding {#deriving-path-encoding-higher-order}

The encoding is adjusted in the natural way, encoding the `drv` field recursively using the same deriving path encoding.
The result of this is that it is possible to have a chain of `^<output-name>` at the end of the final string, as opposed to just a single one.

> **Example**
>
> ```
> /nix/store/lxrn8v5aamkikg6agxwdqd1jz7746wz4-firefox-98.0.2.drv^foo.drv^bar.drv^out
> |----------------------------------------------------------------------------| |-|
> inner deriving path (usual encoding)                                           output name
> |--------------------------------------------------------------------| |-----|
> even more inner deriving path (usual encoding)                         output name
> |------------------------------------------------------------| |-----|
> innermost constant store path (usual encoding)                 output name
> ```

[Nix instance]: https://nix.dev/manual/nix/latest/glossary.html#gloss-nix-instance

## Related cairns

- [[nix-reference]]
