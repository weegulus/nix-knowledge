+++
name = "nix-builtin-concatstringssep"
description = "builtins.concatStringsSep -- Concatenate a list of strings with a separator between each element, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-concatstringssep", "lib-concatstringssep", "lib-join", "lib-strings-concatstringssep", "lib-strings-join"]
related = ["nix-reference", "nix-lib-strings-concatstringssep", "nix-lib-strings-join"]
status = "active"
verified = "2026-12-08"
+++

# builtins.concatStringsSep

`builtins.concatStringsSep separator list` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Concatenate a list of strings with a separator between each
element, e.g. `concatStringsSep "/" ["usr" "local" "bin"] ==
"usr/local/bin"`.

## doc (nixsuper 2.35.0pre-b327961)

Concatenate a list of strings with a separator between each
element, e.g. `concatStringsSep "/" ["usr" "local" "bin"] ==
"usr/local/bin"`.

# Time Complexity

O(n + m) (amortized) where:

n = number of list elements
m = total length of output string

## noogle

https://noogle.dev/f/builtins/concatStringsSep/

aliases: `lib.concatStringsSep`, `lib.join`, `lib.strings.concatStringsSep`, `lib.strings.join`
