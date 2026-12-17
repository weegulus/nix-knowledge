+++
name = "nix-builtin-catattrs"
description = "builtins.catAttrs -- Collect each attribute named *attr* from a list of attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-catattrs", "lib-attrsets-catattrs", "lib-catattrs"]
related = ["nix-reference", "nix-lib-attrsets-catattrs"]
status = "active"
verified = "2026-12-08"
+++

# builtins.catAttrs

`builtins.catAttrs attr list` -- function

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

Collect each attribute named *attr* from a list of attribute
sets.  Attrsets that don't contain the named attribute are
ignored. For example,

```nix
builtins.catAttrs "a" [{a = 1;} {b = 0;} {a = 2;}]
```

evaluates to `[1 2]`.

Has `O(n)` time complexity, where `n` is the size of the *list*.

## doc (lix 2.95.4)

Collect each attribute named *attr* from a list of attribute
sets.  Attrsets that don't contain the named attribute are
ignored. For example,

```nix
builtins.catAttrs "a" [{a = 1;} {b = 0;} {a = 2;}]
```

evaluates to `[1 2]`.

## doc (nixsuper 2.35.0pre-b327961)

Collect each attribute named *attr* from a list of attribute
sets.  Attrsets that don't contain the named attribute are
ignored. For example,

```nix
builtins.catAttrs "a" [{a = 1;} {b = 0;} {a = 2;}]
```

evaluates to `[1 2]`.

# Time Complexity

O(n * log m) where:

n = list length
m = number of attributes per set

## noogle

https://noogle.dev/f/builtins/catAttrs/

aliases: `lib.attrsets.catAttrs`, `lib.catAttrs`
