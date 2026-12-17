+++
name = "nix-setting-eval-attrset-update-layer-rhs-threshold"
description = "nix.conf setting eval-attrset-update-layer-rhs-threshold -- Tunes the maximum size of an attribute set that, when used as a right operand in an attribute set update expression, uses a more space-efficient linked-list representation of attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-attrset-update-layer-rhs-threshold"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-attrset-update-layer-rhs-threshold

`eval-attrset-update-layer-rhs-threshold = ...` in nix.conf, `--eval-attrset-update-layer-rhs-threshold` / `--option eval-attrset-update-layer-rhs-threshold ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `16` |  |
| nix 2.36.0 | yes | `16` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `16` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `16` |  |
| nixdram 2.36.0-4 | yes | `16` |  |
| nixsuper 2.35.0pre-b327961 | yes | `16` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Tunes the maximum size of an attribute set that, when used
as a right operand in an [attribute set update expression](https://nix.dev/manual/nix/latest/language/operators.html#update),
uses a more space-efficient linked-list representation of attribute sets.

Setting this to larger values generally leads to less memory allocations,
but may lead to worse evaluation performance.

A value of `0` disables this optimization completely.

This is an advanced performance tuning option and typically should not be changed.
The default value is chosen to balance performance and memory usage. On 32 bit systems
where memory is scarce, the default is a large value to reduce the amount of allocations.
