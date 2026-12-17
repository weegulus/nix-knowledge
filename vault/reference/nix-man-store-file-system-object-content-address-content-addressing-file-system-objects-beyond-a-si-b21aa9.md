---
source: cairns/nix-man-store-file-system-object-content-address-content-addressing-file-system-objects-beyond-a-si-b21aa9.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-file-system-object-content-address-content-addressing-file-system-objects-beyond-a-si-b21aa9

> nix 2.35.6+jobserver (live) manual, store/file-system-object/content-address.md: Content addressing File System Objects beyond a single serialisation pass -- Serialising the entire tree and then hashing that binary string is not the only option for content addressing, however.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html

## Content addressing File System Objects beyond a single serialisation pass

Serialising the entire tree and then hashing that binary string is not the only option for content addressing, however.
Another technique is that of a [Merkle graph](https://en.wikipedia.org/wiki/Merkle_tree), where previously computed hashes are included in subsequent byte strings to be hashed.

In particular, the Merkle graphs can match the original graph structure of file system objects:
we can first hash (serialised) child file system objects, and then hash parent objects using the hashes of their children in the serialisation (to be hashed) of the parent file system objects.

Currently, there is one such Merkle DAG content addressing method supported.

## Related cairns

- [[nix-reference]]
