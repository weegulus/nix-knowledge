+++
name = "nix-dp-shadow-internal-symbols"
description = "deprecated language feature shadow-internal-symbols -- Shadowing symbol names used internally by the parser is deprecated."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-shadow-internal-symbols"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: shadow-internal-symbols

re-allow with `extra-deprecated-features = shadow-internal-symbols` in nix.conf (Lix's deprecation mechanism).

## availability

| implementation | known |
|---|---|
| nix 2.35.6+jobserver (live) | no (no deprecated-features mechanism dumped) |
| nix 2.36.0 | no (no deprecated-features mechanism dumped) |
| determinate 3.24.5-main.59ec5e4 | no (no deprecated-features mechanism dumped) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no (no deprecated-features mechanism dumped) |
| nixdram 2.36.0-4 | no (no deprecated-features mechanism dumped) |
| nixsuper 2.35.0pre-b327961 | no (no deprecated-features mechanism dumped) |

## doc (lix 2.95.4, lix 2.96.0)

Shadowing symbol names used internally by the parser is deprecated.
As an example, `5 - 3` internally expands to `__sub 5 3` in the parser.
`__sub` is a symbol name in global scope, which could be shadowed by let bindings like any other.
Shadowing internal symbols is deprecated because it can lead to confusing unintended semantics in code.
Using this to override operators with custom implementations is not supported and will lead to unintended semantics.
(For example, overriding `__lessThan` will be ignored within builtin functions that perform comparison operations like sorting.)

Note that the check happens at usage site, so `let __sub = null; in body` remains allowed for as long as `body` does not contain a subtraction operation.
Similarly, `let __sub = null; in __sub` remains allowed here because the explicit `__sub` usage is obvious and there is less potential for confusion.

Affected symbol names:

- `__sub`
- `__mul`
- `__div`
- `__lessThan`
- `true`
- `false`
- `null`
