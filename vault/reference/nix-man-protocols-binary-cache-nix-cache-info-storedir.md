---
source: cairns/nix-man-protocols-binary-cache-nix-cache-info-storedir.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-binary-cache-nix-cache-info-storedir

> nix 2.35.6+jobserver (live) manual, protocols/binary-cache/nix-cache-info.md: `StoreDir` -- The Nix store directory path that this cache was built for (e.g., `/nix/store`).

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/binary-cache/nix-cache-info.md`
url: https://nix.dev/manual/nix/latest/protocols/binary-cache/nix-cache-info.html

### `StoreDir`

The Nix store directory path that this cache was built for (e.g., `/nix/store`).

If present, Nix verifies that this matches the client's store directory:

```
error: binary cache 'https://example.com' is for Nix stores with prefix '/nix/store', not '/home/user/nix/store'
```

## Related cairns

- [[nix-reference]]
