---
source: cairns/nix-man-store-file-system-object-content-address-flat-serial-flat.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-file-system-object-content-address-flat-serial-flat

> nix 2.35.6+jobserver (live) manual, store/file-system-object/content-address.md: Flat { #serial-flat } -- A single file object can just be hashed by its contents.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html

### Flat { #serial-flat }

A single file object can just be hashed by its contents.
This is not enough information to encode the fact that the file system object is a file,
but if we *already* know that the FSO is a single non-executable file by other means, it is sufficient.

Because the hashed data is just the raw file, as is, this choice is good for compatibility with other systems.
For example, Unix commands like `sha256sum` or `sha1sum` will produce hashes for single files that match this.

## Related cairns

- [[nix-reference]]
