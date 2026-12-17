+++
name = "nix-builtin-listtoattrs"
description = "builtins.listToAttrs -- Construct a set from a list specifying the names and values of each attribute."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-listtoattrs", "lib-attrsets-listtoattrs", "lib-listtoattrs"]
related = ["nix-reference", "nix-lib-attrsets-listtoattrs"]
status = "active"
verified = "2026-12-08"
+++

# builtins.listToAttrs

`builtins.listToAttrs e` -- function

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

Construct a set from a list specifying the names and values of each
attribute. Each element of the list should be a set consisting of a
string-valued attribute `name` specifying the name of the attribute,
and an attribute `value` specifying its value.

In case of duplicate occurrences of the same name, the first
takes precedence.

Example:

```nix
builtins.listToAttrs
  [ { name = "foo"; value = 123; }
    { name = "bar"; value = 456; }
    { name = "bar"; value = 420; }
  ]
```

evaluates to

```nix
{ foo = 123; bar = 456; }
```

Has `O(n log n)` time complexity, where `n` is size of the list.

## doc (lix 2.95.4)

Construct a set from a list specifying the names and values of each
attribute. Each element of the list should be a set consisting of a
string-valued attribute `name` specifying the name of the attribute,
and an attribute `value` specifying its value.

In case of duplicate occurrences of the same name, the first
takes precedence.

Example:

```nix
builtins.listToAttrs
  [ { name = "foo"; value = 123; }
    { name = "bar"; value = 456; }
    { name = "bar"; value = 420; }
  ]
```

evaluates to

```nix
{ foo = 123; bar = 456; }
```

## doc (nixsuper 2.35.0pre-b327961)

Construct a set from a list specifying the names and values of each
attribute. Each element of the list should be a set consisting of a
string-valued attribute `name` specifying the name of the attribute,
and an attribute `value` specifying its value.

In case of duplicate occurrences of the same name, the first
takes precedence.

Example:

```nix
builtins.listToAttrs
  [ { name = "foo"; value = 123; }
    { name = "bar"; value = 456; }
    { name = "bar"; value = 420; }
  ]
```

evaluates to

```nix
{ foo = 123; bar = 456; }
```

# Time Complexity

O(n log n) where n = number of list elements

## noogle

https://noogle.dev/f/builtins/listToAttrs/

aliases: `lib.attrsets.listToAttrs`, `lib.listToAttrs`
