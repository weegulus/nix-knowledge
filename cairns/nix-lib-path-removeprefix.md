+++
name = "nix-lib-path-removeprefix"
description = "lib.path.removePrefix -- Remove the first path as a component-wise prefix from the second path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-removeprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.removePrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:348` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/removePrefix/

Remove the first path as a component-wise prefix from the second path.
The result is a [normalised subpath string](#function-library-lib.path.subpath.normalise).

Laws:

- Inverts [`append`](#function-library-lib.path.append) for [normalised subpath string](#function-library-lib.path.subpath.normalise):

      removePrefix p (append p s) == subpath.normalise s

# Inputs

`path1`

: 1\. Function argument

# Type

```
removePrefix :: Path -> Path -> String
```

# Examples
:::{.example}
## `removePrefix` usage example

```nix
removePrefix /foo /foo/bar/baz
=> "./bar/baz"
removePrefix /foo /foo
=> "./."
removePrefix /foo/bar /foo
=> <error>
removePrefix /. /foo
=> "./foo"
```

:::
