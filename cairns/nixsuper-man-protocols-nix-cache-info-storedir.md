+++
name = "nixsuper-man-protocols-nix-cache-info-storedir"
description = "nixsuper 2.35.0pre-b327961 manual, protocols/nix-cache-info.md: `StoreDir` -- The Nix store directory path that this cache was built for (e.g., `/nix/store`)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/qxln0kp6mi6v66958ipwdc9fcf47h8n7-source/doc/manual/source/protocols/nix-cache-info.md`

### `StoreDir`

The Nix store directory path that this cache was built for (e.g., `/nix/store`).

If present, Nix verifies that this matches the client's store directory:

```
error: binary cache 'https://example.com' is for Nix stores with prefix '/nix/store', not '/home/user/nix/store'
```
