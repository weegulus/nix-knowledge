+++
name = "nix-xp-wasm-builtin"
description = "experimental feature wasm-builtin -- Enable the use of the `builtins.wasm` built-in function in the Nix language."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-wasm-builtin"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: wasm-builtin

enable with `experimental-features = wasm-builtin` (or `extra-experimental-features`) in nix.conf.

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

Enable the use of the [`builtins.wasm`](@docroot@/language/builtins.md) built-in function in the Nix language.
`builtins.wasm` allows calling WebAssembly functions from Nix expressions.


Refer to [wasm-builtin tracking issue]() for feature tracking.
