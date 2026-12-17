+++
name = "nix-builtin-mapattrs"
description = "builtins.mapAttrs -- Apply function *f* to every element of *attrset*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-mapattrs", "lib-attrsets-mapattrs", "lib-mapattrs"]
related = ["nix-reference", "nix-lib-attrsets-mapattrs"]
status = "active"
verified = "2026-12-08"
+++

# builtins.mapAttrs

`builtins.mapAttrs f attrset` -- function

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

Apply function *f* to every element of *attrset*. For example,

```nix
builtins.mapAttrs (name: value: value * 10) { a = 1; b = 2; }
```

evaluates to `{ a = 10; b = 20; }`.

Has `O(n)` time complexity, where `n` is the size of the *attrset*.
Note that no calls to *f* are performed by the builtin.
The function *f* is called on demand when a resulting attribute value is evaluated.

## doc (lix 2.95.4)

Apply function *f* to every element of *attrset*. For example,

```nix
builtins.mapAttrs (name: value: value * 10) { a = 1; b = 2; }
```

evaluates to `{ a = 10; b = 20; }`.

## doc (nixsuper 2.35.0pre-b327961)

Apply function *f* to every element of *attrset*. For example,

```nix
builtins.mapAttrs (name: value: value * 10) { a = 1; b = 2; }
```

evaluates to `{ a = 10; b = 20; }`.

# Time Complexity

O(n) where:

n = number of attributes

Calls to `f` are performed afterwards, when needed.

## noogle

https://noogle.dev/f/builtins/mapAttrs/

aliases: `lib.attrsets.mapAttrs`, `lib.mapAttrs`
