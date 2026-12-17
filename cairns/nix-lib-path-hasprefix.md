+++
name = "nix-lib-path-hasprefix"
description = "lib.path.hasPrefix -- Whether the first path is a component-wise prefix of the second path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-hasprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.hasPrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:285` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/hasPrefix/

Whether the first path is a component-wise prefix of the second path.

Laws:

- `hasPrefix p q` is only true if [`q == append p s`](#function-library-lib.path.append) for some [subpath](#function-library-lib.path.subpath.isValid) `s`.

- `hasPrefix` is a [non-strict partial order](https://en.wikipedia.org/wiki/Partially_ordered_set#Non-strict_partial_order) over the set of all path values.

# Inputs

`path1`

: 1\. Function argument

# Type

```
hasPrefix :: Path -> Path -> Bool
```

# Examples
:::{.example}
## `hasPrefix` usage example

```nix
hasPrefix /foo /foo/bar
=> true
hasPrefix /foo /foo
=> true
hasPrefix /foo/bar /foo
=> false
hasPrefix /. /foo
=> true
```

:::
