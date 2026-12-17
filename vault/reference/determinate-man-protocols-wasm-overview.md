---
source: cairns/determinate-man-protocols-wasm-overview.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-wasm-overview

> determinate 3.24.5-main.59ec5e4 manual, protocols/wasm.md: Overview -- WebAssembly modules can interact with Nix values through a host interface that provides functions for creating and inspecting Nix values.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/wasm.md`

## Overview

WebAssembly modules can interact with Nix values through a host interface that provides functions for creating and inspecting Nix values. The WASM module receives Nix values as opaque `ValueId` handles and uses host functions to work with them.

The `builtins.wasm` builtin takes two arguments:
1. A configuration attribute set with the following attributes:
   - `path` - Path to the WebAssembly module (required)
   - `function` - Name of the Wasm function to call (required for non-WASI modules, not allowed for WASI modules)
2. The argument value to pass to the function

WASI mode is automatically detected by checking if the module imports from `wasi_snapshot_preview1`. There are two calling conventions:

- **Non-WASI mode** (no WASI imports) calls the Wasm export specified by `function` directly. The function receives its input as a `ValueId` parameter and returns a `ValueId`.
- **WASI mode** (when the module imports from `wasi_snapshot_preview1`) runs the WASI module's `_start` entry point. The input `ValueId` is passed as a command-line argument (`argv[1]`), and the result is returned by calling the `return_to_nix` host function.

## Related cairns

- [[nix-reference]]
