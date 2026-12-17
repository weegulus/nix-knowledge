---
source: cairns/nix-man-store-store-path-relocating-store-objects.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-path-relocating-store-objects

> nix 2.35.6+jobserver (live) manual, store/store-path.md: Relocating store objects -- The inclusion of the store directory path in the full rendered store path means that the full rendered store path is not just derived from the referenced sto...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-path.md`
url: https://nix.dev/manual/nix/latest/store/store-path.html

## Relocating store objects

The inclusion of the store directory path in the full rendered store path means that the full rendered store path is not just derived from the referenced store object itself, but depends on the store that the store object is in.
(And actually, all of the currently-supported ways of computing the digest of a store path also depend on the store directory path, as described in the [specification of store path digests](https://nix.dev/manual/nix/latest/protocols/store-path.html).
So this is also true even just for store path base names, in general.)

It is therefore important to consider which store a given store object belongs to:
Files in the store object can contain store paths, and processes may read these paths.
Nix can only guarantee referential integrity if store paths do not cross store boundaries.

One can only copy store objects to a different store if

- The source and target stores' directories match

  or

- The store object in question has no references, that is, contains no store paths

One cannot copy a store object to a store with a different store directory.
Instead, it has to be rebuilt, together with all its dependencies.
It is in general not enough to replace the store directory string in file contents, as this may render executables unusable by invalidating their internal offsets or checksums.

## Related cairns

- [[nix-reference]]
