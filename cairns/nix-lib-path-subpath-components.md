+++
name = "nix-lib-path-subpath-components"
description = "lib.path.subpath.components -- Split a subpath into its path component strings."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-subpath-components"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.subpath.components

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:711` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/subpath/components/

Split [a subpath](#function-library-lib.path.subpath.isValid) into its path component strings.
Throw an error if the subpath isn't valid.
Note that the returned path components are also [valid subpath strings](#function-library-lib.path.subpath.isValid), though they are intentionally not [normalised](#function-library-lib.path.subpath.normalise).

Laws:

- Splitting a subpath into components and [joining](#function-library-lib.path.subpath.join) the components gives the same subpath but [normalised](#function-library-lib.path.subpath.normalise):

      subpath.join (subpath.components s) == subpath.normalise s

# Inputs

`subpath`

: The subpath string to split into components

# Type

```
subpath.components :: String -> [String]
```

# Examples
:::{.example}
## `subpath.components` usage example

```nix
subpath.components "."
=> [ ]

subpath.components "./foo//bar/./baz/"
=> [ "foo" "bar" "baz" ]

subpath.components "/foo"
=> <error>
```

:::
