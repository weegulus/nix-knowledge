---
source: cairns/nix-man-protocols-nix32-byte-order.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-nix32-byte-order

> nix 2.35.6+jobserver (live) manual, protocols/nix32.md: Byte Order -- Nix32 encoding processes the hash bytes from the end (last byte first), while base-16 encoding processes from the beginning (first byte first).

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/nix32.md`
url: https://nix.dev/manual/nix/latest/protocols/nix32.html

## Byte Order

Nix32 encoding processes the hash bytes from the end (last byte first), while base-16 encoding processes from the beginning (first byte first).

Consequently, the string sort order is determined primarily by the first bytes for base-16, and by the last bytes for Nix32.

## Related cairns

- [[nix-reference]]
