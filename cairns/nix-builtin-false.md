+++
name = "nix-builtin-false"
description = "builtins.false -- Primitive value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-false"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.false

`builtins.false` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes (Boolean) |
| nix 2.36.0 | yes (Boolean) |
| determinate 3.24.5-main.59ec5e4 | yes (Boolean) |
| lix 2.95.4 | yes (Boolean) |
| lix 2.96.0 | yes (Boolean) |
| manix 2.37.0pre-5cc4538 | yes (Boolean) |
| nixdram 2.36.0-4 | yes (Boolean) |
| nixsuper 2.35.0pre-b327961 | yes (Boolean) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Primitive value.

It can be returned by
[comparison operators](https://nix.dev/manual/nix/latest/language/operators.html#comparison)
and used in
[conditional expressions](https://nix.dev/manual/nix/latest/language/syntax.html#conditionals).

The name `false` is not special, and can be shadowed:

```nix-repl
nix-repl> let false = 1; in false
1
```
