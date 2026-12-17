---
source: cairns/nix-man-store-store-object.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-object

> nix 2.35.6+jobserver (live) manual, store/store-object.md: Store Object -- A Nix store is a collection of *store objects* with *references* between them.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object.md`
url: https://nix.dev/manual/nix/latest/store/store-object.html

## Store Object

A Nix store is a collection of *store objects* with *references* between them.
A store object consists of

  - A [file system object](./file-system-object.md) as data

  - A set of [store paths](./store-path.md) as references to store objects

## Related cairns

- [[nix-reference]]
