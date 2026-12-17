+++
name = "nix-builtin-stringlength"
description = "builtins.stringLength -- Return the number of bytes of the string *e*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-stringlength", "lib-stringlength", "lib-strings-stringlength"]
related = ["nix-reference", "nix-lib-strings-stringlength"]
status = "active"
verified = "2026-12-08"
+++

# builtins.stringLength

`builtins.stringLength e` -- function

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

Return the number of bytes of the string *e*. If *e* is not a string,
evaluation is aborted.

## doc (lix 2.95.4, lix 2.96.0)

Return the length of the string *e*. If *e* is not a string,
evaluation is aborted.

## noogle

https://noogle.dev/f/builtins/stringLength/

aliases: `lib.stringLength`, `lib.strings.stringLength`
