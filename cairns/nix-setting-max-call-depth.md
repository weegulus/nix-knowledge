+++
name = "nix-setting-max-call-depth"
description = "nix.conf setting max-call-depth -- The maximum function call depth to allow before erroring."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-call-depth"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-call-depth

`max-call-depth = ...` in nix.conf, `--max-call-depth` / `--option max-call-depth ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `10000` |  |
| nix 2.36.0 | yes | `10000` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `10000` |  |
| lix 2.95.4 | yes | `10000` |  |
| lix 2.96.0 | yes | `10000` |  |
| manix 2.37.0pre-5cc4538 | yes | `10000` |  |
| nixdram 2.36.0-4 | yes | `10000` |  |
| nixsuper 2.35.0pre-b327961 | yes | `10000` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The maximum function call depth to allow before erroring.

## doc (determinate 3.24.5-main.59ec5e4)

The maximum evaluation depth to allow before failing with the error `stack overflow; max-call-depth exceeded`.
This catches deep or infinite recursion before it overflows the stack and crashes Nix.

Each nested function call and attribute selection counts as one level.
So does each level of nesting in operations that traverse values recursively, such as `builtins.deepSeq`, `builtins.toJSON`, `builtins.toXML`, equality tests, string coercion and printing values.

Raising this limit allows deeper recursion, but if it's too high, Nix can run out of stack space and crash.
