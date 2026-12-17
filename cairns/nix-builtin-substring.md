+++
name = "nix-builtin-substring"
description = "builtins.substring -- Return the substring of *s* from byte position *start* (zero-based) up to but not including *start + len*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-substring", "lib-strings-substring", "lib-substring"]
related = ["nix-reference", "nix-lib-strings-substring"]
status = "active"
verified = "2026-12-08"
+++

# builtins.substring

`builtins.substring start len s` -- function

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

Return the substring of *s* from byte position *start*
(zero-based) up to but not including *start + len*. If *start* is
greater than the length of the string, an empty string is returned.
If *start + len* lies beyond the end of the string or *len* is `-1`,
only the substring up to the end of the string is returned.
*start* must be non-negative.
For example,

```nix
builtins.substring 0 3 "nixos"
```

evaluates to `"nix"`.

## doc (lix 2.95.4, lix 2.96.0)

Return the substring of *s* from character position *start*
(zero-based) up to but not including *start + len*. If *start* is
greater than the length of the string, an empty string is returned,
and if *start + len* lies beyond the end of the string or *len*
is negative, only the substring up to the end of the string is
returned. *start* must be non-negative. For example,

```nix
builtins.substring 0 3 "nixos"
```

evaluates to `"nix"`, and

```nix
builtins.substring 3 (-1) "nixos"
```

evaluates to `"os"`.

## noogle

https://noogle.dev/f/builtins/substring/

aliases: `lib.strings.substring`, `lib.substring`
