---
source: cairns/nix-man-store-store-object-content-address-nix-archive-method-nix-archive.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-object-content-address-nix-archive-method-nix-archive

> nix 2.35.6+jobserver (live) manual, store/store-object/content-address.md: Nix Archive { #method-nix-archive } -- This uses the corresponding Nix Archive method of file system object content addressing.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/store-object/content-address.html

### Nix Archive { #method-nix-archive }

This uses the corresponding [Nix Archive](../file-system-object/content-address.md#serial-nix-archive) method of file system object content addressing.

References (to other store objects and self-references alike) are supported so long as the hash algorithm is SHA-256, but not (neither kind) otherwise.

## Related cairns

- [[nix-reference]]
