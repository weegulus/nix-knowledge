+++
name = "nix-builtin-typeof"
description = "builtins.typeOf -- Return a string representing the type of the value *e*, namely `\"int\"`, `\"bool\"`, `\"string\"`, `\"path\"`, `\"null\"`, `\"set\"`, `\"list\"`, `\"lambda\"` or `\"float\"`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-typeof", "lib-strings-typeof", "lib-typeof"]
related = ["nix-reference", "nix-lib-strings-typeof"]
status = "active"
verified = "2026-12-08"
+++

# builtins.typeOf

`builtins.typeOf e` -- function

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

Return a string representing the type of the value *e*, namely
`"int"`, `"bool"`, `"string"`, `"path"`, `"null"`, `"set"`,
`"list"`, `"lambda"` or `"float"`.

## noogle

https://noogle.dev/f/builtins/typeOf/

aliases: `lib.strings.typeOf`, `lib.typeOf`
