---
source: cairns/nix-man-store-store-object-content-address-file-system-objects.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-object-content-address-file-system-objects

> nix 2.35.6+jobserver (live) manual, store/store-object/content-address.md: File System Objects -- With all currently-supported store object content-addressing methods, the file system object is always [content-addressed][fso-ca] first, and then that hash...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/store-object/content-address.html

### File System Objects

With all currently-supported store object content-addressing methods, the file system object is always [content-addressed][fso-ca] first, and then that hash is incorporated into content address computation for the store object.

## Related cairns

- [[nix-reference]]
