---
source: cairns/determinate-man-protocols-wasm-function-operations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-function-operations

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Function Operations -- `call_function(fun: ValueId, ptr: u32, len: u32) -> ValueId` Calls a Nix function with arguments.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

### Function Operations

#### `call_function(fun: ValueId, ptr: u32, len: u32) -> ValueId`

Calls a Nix function with arguments.

**Parameters:**
- `fun` - ID of a Nix function value
- `ptr` - Pointer to array of `ValueId` arguments in Wasm memory
- `len` - Number of arguments

**Returns:** Value ID of the function result

#### `make_app(fun: ValueId, ptr: u32, len: u32) -> ValueId`

Creates a lazy or partially applied function application.

**Parameters:**
- `fun` - ID of a Nix function value
- `ptr` - Pointer to array of `ValueId` arguments in Wasm memory
- `len` - Number of arguments

**Returns:** Value ID of the unevaluated application

## Related cairns

- [[nix-reference]]
