+++
name = "nix-builtin-hashstring"
description = "builtins.hashString -- Return a base-16 representation of the cryptographic hash of string *s*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-hashstring", "lib-hashstring"]
related = ["nix-reference", "nix-lib-hashstring"]
status = "active"
verified = "2026-12-08"
+++

# builtins.hashString

`builtins.hashString type s` -- function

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

Return a base-16 representation of the cryptographic hash of string
*s*. The hash algorithm specified by *type* must be one of `"md5"`,
`"sha1"`, `"sha256"` or `"sha512"`.

## noogle

https://noogle.dev/f/builtins/hashString/

aliases: `lib.hashString`
