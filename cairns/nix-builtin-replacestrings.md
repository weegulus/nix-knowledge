+++
name = "nix-builtin-replacestrings"
description = "builtins.replaceStrings -- Given string *s*, replace every occurrence of the strings in *from* with the corresponding string in *to*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-replacestrings", "lib-replacestrings", "lib-strings-replacestrings"]
related = ["nix-reference", "nix-lib-strings-replacestrings"]
status = "active"
verified = "2026-12-08"
+++

# builtins.replaceStrings

`builtins.replaceStrings from to s` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Given string *s*, replace every occurrence of the strings in *from*
with the corresponding string in *to*.

The argument *to* is lazy, that is, it is only evaluated when its corresponding pattern in *from* is matched in the string *s*

Example:

```nix
builtins.replaceStrings ["oo" "a"] ["a" "i"] "foobar"
```

evaluates to `"fabir"`.

Has `O(n k)` time complexity, where `n` is the length of *s* and `k` is the number of replacements.

## doc (lix 2.95.4)

Given string *s*, replace every occurrence of the strings in *from*
with the corresponding string in *to*.

The argument *to* is lazy, that is, it is only evaluated when its corresponding pattern in *from* is matched in the string *s*

Example:

```nix
builtins.replaceStrings ["oo" "a"] ["a" "i"] "foobar"
```

evaluates to `"fabir"`.

## doc (nixsuper 2.35.0pre-b327961)

Given string *s*, replace every occurrence of the strings in *from*
with the corresponding string in *to*.

The argument *to* is lazy, that is, it is only evaluated when its corresponding pattern in *from* is matched in the string *s*

Example:

```nix
builtins.replaceStrings ["oo" "a"] ["a" "i"] "foobar"
```

evaluates to `"fabir"`.

# Time Complexity

O(n * k * c) (worst case) where:

n = length of input string
k = number of replacement patterns
c = average length of patterns in 'from' list

## noogle

https://noogle.dev/f/builtins/replaceStrings/

aliases: `lib.replaceStrings`, `lib.strings.replaceStrings`
