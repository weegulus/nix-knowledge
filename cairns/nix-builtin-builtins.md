+++
name = "nix-builtin-builtins"
description = "builtins.builtins -- Contains all the built-in functions and values."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-builtins"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.builtins

`builtins.builtins` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes (set) |
| nix 2.36.0 | yes (set) |
| determinate 3.24.5-main.59ec5e4 | yes (set) |
| lix 2.95.4 | yes (set) |
| lix 2.96.0 | yes (set) |
| manix 2.37.0pre-5cc4538 | yes (set) |
| nixdram 2.36.0-4 | yes (set) |
| nixsuper 2.35.0pre-b327961 | yes (set) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Contains all the built-in functions and values.

Since built-in functions were added over time, [testing for attributes](./operators.md#has-attribute) in `builtins` can be used for graceful fallback on older Nix installations:

```nix
# if hasContext is not available, we assume `s` has a context
if builtins ? hasContext then builtins.hasContext s else true
```

## doc (lix 2.95.4, lix 2.96.0)

Contains all the [built-in functions](https://docs.lix.systems/manual/lix/stable/language/builtins.html) and values.

Since built-in functions were added over time, [testing for attributes](./operators.md#has-attribute) in `builtins` can be used for graceful fallback on older Nix installations:

```nix
# if hasContext is not available, we assume `s` has a context
if builtins ? hasContext then builtins.hasContext s else true
```
