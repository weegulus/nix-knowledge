+++
name = "nix-builtin-elemat"
description = "builtins.elemAt -- Return element *n* from the list *xs*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-elemat", "lib-elemat", "lib-lists-elemat", "lib-strings-elemat"]
related = ["nix-reference", "nix-lib-strings-elemat"]
status = "active"
verified = "2026-12-08"
+++

# builtins.elemAt

`builtins.elemAt xs n` -- function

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

Return element *n* from the list *xs*. Elements are counted starting
from 0. A fatal error occurs if the index is out of bounds.

## noogle

https://noogle.dev/f/builtins/elemAt/

aliases: `lib.elemAt`, `lib.lists.elemAt`, `lib.strings.elemAt`
