+++
name = "nix-builtin-split"
description = "builtins.split -- Returns a list composed of non matched strings interleaved with the lists of the extended POSIX regular expression *regex* matches of *str*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-split", "lib-split", "lib-strings-split"]
related = ["nix-reference", "nix-lib-strings-split"]
status = "active"
verified = "2026-12-08"
+++

# builtins.split

`builtins.split regex str` -- function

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

Returns a list composed of non matched strings interleaved with the
lists of the [extended POSIX regular
expression](http://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap09.html#tag_09_04)
*regex* matches of *str*. Each item in the lists of matched
sequences is a regex group.

```nix
builtins.split "(a)b" "abc"
```

Evaluates to `[ "" [ "a" ] "c" ]`.

```nix
builtins.split "([ac])" "abc"
```

Evaluates to `[ "" [ "a" ] "b" [ "c" ] "" ]`.

```nix
builtins.split "(a)|(c)" "abc"
```

Evaluates to `[ "" [ "a" null ] "b" [ null "c" ] "" ]`.

```nix
builtins.split "([[:upper:]]+)" " FOO "
```

Evaluates to `[ " " [ "FOO" ] " " ]`.

## noogle

https://noogle.dev/f/builtins/split/

aliases: `lib.split`, `lib.strings.split`
