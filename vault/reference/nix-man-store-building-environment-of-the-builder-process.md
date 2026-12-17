---
source: cairns/nix-man-store-building-environment-of-the-builder-process.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building-environment-of-the-builder-process

> nix 2.35.6+jobserver (live) manual, store/building.md: Environment of the builder process -- This section describes how the `builder` is executed.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html

## Environment of the builder process

This section describes how the [`builder`](./derivation/index.md#builder) is executed.

> **Implementation detail**
>
> Nix prevents multiple [Nix instances][Nix instance] from performing the same build at the same time, for example by acquiring exclusive file locks.

## Related cairns

- [[nix-reference]]
