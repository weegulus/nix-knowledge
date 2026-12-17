---
source: cairns/nix-man-protocols-store-path-store-path-proper.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-store-path-store-path-proper

> nix 2.35.6+jobserver (live) manual, protocols/store-path.md: Store path proper --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/store-path.md`
url: https://nix.dev/manual/nix/latest/protocols/store-path.html

## Store path proper

```ebnf
store-path = store-dir "/" digest "-" name
```
where

- `name` = the name of the store object.

- `store-dir` = the [path of the store directory](https://nix.dev/manual/nix/latest/store/store-path.html#store-directory-path)

- `digest` = [Nix32](https://nix.dev/manual/nix/latest/protocols/nix32.html) representation of the compressed to 160 bits [SHA-256] hash of `fingerprint`.

  For the definition of the hash compression algorithm, please refer to section 5.1 of the [Nix thesis](https://edolstra.github.io/pubs/phd-thesis.pdf).

## Related cairns

- [[nix-reference]]
