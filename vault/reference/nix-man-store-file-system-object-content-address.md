---
source: cairns/nix-man-store-file-system-object-content-address.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-file-system-object-content-address

> nix 2.35.6+jobserver (live) manual, store/file-system-object/content-address.md: Content-Addressing File System Objects -- For many operations, Nix needs to calculate a content addresses of [a file system object][file system object] (FSO).

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html

# Content-Addressing File System Objects

For many operations, Nix needs to calculate [a content addresses](https://nix.dev/manual/nix/latest/glossary.html#gloss-content-address) of [a file system object][file system object] (FSO).
Usually this is needed as part of
[content addressing store objects](../store-object/content-address.md),
since store objects always have a root file system object.
But some command-line utilities also just work on "raw" file system objects, not part of any store object.

Every content addressing scheme Nix uses ultimately involves feeding data into a [hash function](https://en.wikipedia.org/wiki/Hash_function), and getting back an opaque fixed-size digest which is deemed a content address.
The various *methods* of content addressing thus differ in how abstract data (in this case, a file system object and its descendants) are fed into the hash function.

## Related cairns

- [[nix-reference]]
