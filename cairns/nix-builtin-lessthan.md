+++
name = "nix-builtin-lessthan"
description = "builtins.lessThan -- Return `true` if the value *e1* is less than the value *e2*, and `false` otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-lessthan", "lib-lessthan", "lib-trivial-lessthan"]
related = ["nix-reference", "nix-lib-trivial-lessthan"]
status = "active"
verified = "2026-12-08"
+++

# builtins.lessThan

`builtins.lessThan e1 e2` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Return `true` if the value *e1* is less than the value *e2*, and `false` otherwise.
Evaluation aborts if either *e1* or *e2* does not evaluate to a number, string or path.
Furthermore, it aborts if *e2* does not match *e1*'s type according to the aforementioned classification of number, string or path.

## doc (lix 2.95.4, lix 2.96.0)

Return `true` if the number *e1* is less than the number *e2*, and
`false` otherwise. Evaluation aborts if either *e1* or *e2* does not
evaluate to a number.

## noogle

https://noogle.dev/f/builtins/lessThan/

aliases: `lib.lessThan`, `lib.trivial.lessThan`
