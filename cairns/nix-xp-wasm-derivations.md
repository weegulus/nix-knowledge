+++
name = "nix-xp-wasm-derivations"
description = "experimental feature wasm-derivations -- Allow derivations to target the WebAssembly system type (`wasm32-wasip1`)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-wasm-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: wasm-derivations

enable with `experimental-features = wasm-derivations` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Allow derivations to target the WebAssembly system type (`wasm32-wasip1`).
When enabled, derivations with `system = "wasm32-wasip1"` can be built locally
using a WASI runtime environment.


Refer to [wasm-derivations tracking issue]() for feature tracking.
