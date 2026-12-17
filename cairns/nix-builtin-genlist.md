+++
name = "nix-builtin-genlist"
description = "builtins.genList -- Generate list of size *length*, with each element *i* equal to the value returned by *generator* `i`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-genlist", "lib-genlist", "lib-lists-genlist", "lib-strings-genlist"]
related = ["nix-reference", "nix-lib-strings-genlist"]
status = "active"
verified = "2026-12-08"
+++

# builtins.genList

`builtins.genList generator length` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Generate list of size *length*, with each element *i* equal to the
value returned by *generator* `i`. For example,

```nix
builtins.genList (x: x * x) 5
```

returns the list `[ 0 1 4 9 16 ]`.

Has linear time complexity.

## doc (lix 2.95.4)

Generate list of size *length*, with each element *i* equal to the
value returned by *generator* `i`. For example,

```nix
builtins.genList (x: x * x) 5
```

returns the list `[ 0 1 4 9 16 ]`.

## doc (lix 2.96.0)

Generate list of size *length*, with each element *i* equal to the
value returned by *generator* `i`. For example,

```nix
builtins.genList (x: x * x) 5
```

returns the list `[ 0 1 4 9 16 ]`.

Makes `length` calls to `generator`.

## doc (nixsuper 2.35.0pre-b327961)

Generate list of size *length*, with each element *i* equal to the
value returned by *generator* `i`. For example,

```nix
builtins.genList (x: x * x) 5
```

returns the list `[ 0 1 4 9 16 ]`.

# Time Complexity

Complexity of `genList generator n`: O(n)

Complexity of `deepSeq (genList generator n)`: O(n * T_f)

where:

n = requested length
T_f = `generator` call evaluation time

## noogle

https://noogle.dev/f/builtins/genList/

aliases: `lib.genList`, `lib.lists.genList`, `lib.strings.genList`
