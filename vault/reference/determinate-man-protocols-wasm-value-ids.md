---
source: cairns/determinate-man-protocols-wasm-value-ids.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-value-ids

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Value IDs -- Nix values are represented in Wasm code as a `u32` referred to below as a `ValueId`.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

## Value IDs

Nix values are represented in Wasm code as a `u32` referred to below as a `ValueId`. These are opaque handles that reference values managed by the Nix evaluator. Value ID 0 is reserved to represent a missing attribute lookup result.

## Related cairns

- [[nix-reference]]
