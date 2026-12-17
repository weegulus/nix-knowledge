+++
name = "nix-builtin-deepseq"
description = "builtins.deepSeq -- This is like `seq e1 e2`, except that *e1* is evaluated *deeply*: if it’s a list or set, its elements or attributes are also evaluated recursively."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-deepseq", "lib-deepseq", "lib-trivial-deepseq"]
related = ["nix-reference", "nix-lib-trivial-deepseq"]
status = "active"
verified = "2026-12-08"
+++

# builtins.deepSeq

`builtins.deepSeq e1 e2` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

This is like `seq e1 e2`, except that *e1* is evaluated *deeply*:
if it’s a list or set, its elements or attributes are also
evaluated recursively.

## noogle

https://noogle.dev/f/builtins/deepSeq/

aliases: `lib.deepSeq`, `lib.trivial.deepSeq`
