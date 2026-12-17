+++
name = "nix-builtin-removeattrs"
description = "builtins.removeAttrs -- Remove the attributes listed in *list* from *set*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-removeattrs", "lib-attrsets-removeattrs", "lib-removeattrs"]
related = ["nix-reference", "nix-lib-attrsets-removeattrs"]
status = "active"
verified = "2026-12-08"
+++

# builtins.removeAttrs

`builtins.removeAttrs set list` -- function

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

Remove the attributes listed in *list* from *set*. The attributes
don’t have to exist in *set*. For instance,

```nix
removeAttrs { x = 1; y = 2; z = 3; } [ "a" "x" "z" ]
```

evaluates to `{ y = 2; }`.

Has `O(n + k log k)` time complexity, where `n` is number of attributes in the *set* and `k` is the size of *list*.

## doc (lix 2.95.4)

Remove the attributes listed in *list* from *set*. The attributes
don’t have to exist in *set*. For instance,

```nix
removeAttrs { x = 1; y = 2; z = 3; } [ "a" "x" "z" ]
```

evaluates to `{ y = 2; }`.

## doc (nixsuper 2.35.0pre-b327961)

Remove the attributes listed in *list* from *set*. The attributes
don’t have to exist in *set*. For instance,

```nix
removeAttrs { x = 1; y = 2; z = 3; } [ "a" "x" "z" ]
```

evaluates to `{ y = 2; }`.

# Time Complexity

O(n + k log k) where:

n = number of attributes in input set
k = number of attribute names to remove

## noogle

https://noogle.dev/f/builtins/removeAttrs/

aliases: `lib.attrsets.removeAttrs`, `lib.removeAttrs`
