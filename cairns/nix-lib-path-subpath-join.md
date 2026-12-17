+++
name = "nix-lib-path-subpath-join"
description = "lib.path.subpath.join -- Join subpath strings together using `/`, returning a normalised subpath string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-subpath-join"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.subpath.join

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:651` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/subpath/join/

Join subpath strings together using `/`, returning a normalised subpath string.

Like `concatStringsSep "/"` but safer, specifically:

- All elements must be [valid subpath strings](#function-library-lib.path.subpath.isValid).

- The result gets [normalised](#function-library-lib.path.subpath.normalise).

- The edge case of an empty list gets properly handled by returning the neutral subpath `"./."`.

Laws:

- Associativity:

      subpath.join [ x (subpath.join [ y z ]) ] == subpath.join [ (subpath.join [ x y ]) z ]

- Identity - `"./."` is the neutral element for normalised paths:

      subpath.join [ ] == "./."
      subpath.join [ (subpath.normalise p) "./." ] == subpath.normalise p
      subpath.join [ "./." (subpath.normalise p) ] == subpath.normalise p

- Normalisation - the result is [normalised](#function-library-lib.path.subpath.normalise):

      subpath.join ps == subpath.normalise (subpath.join ps)

- For non-empty lists, the implementation is equivalent to [normalising](#function-library-lib.path.subpath.normalise) the result of `concatStringsSep "/"`.
  Note that the above laws can be derived from this one:

      ps != [] -> subpath.join ps == subpath.normalise (concatStringsSep "/" ps)

# Inputs

`subpaths`

: The list of subpaths to join together

# Type

```
subpath.join :: [String] -> String
```

# Examples
:::{.example}
## `subpath.join` usage example

```nix
subpath.join [ "foo" "bar/baz" ]
=> "./foo/bar/baz"

# normalise the result
subpath.join [ "./foo" "." "bar//./baz/" ]
=> "./foo/bar/baz"

# passing an empty list results in the current directory
subpath.join [ ]
=> "./."

# elements must be valid subpath strings
subpath.join [ /foo ]
=> <error>
subpath.join [ "" ]
=> <error>
subpath.join [ "/foo" ]
=> <error>
subpath.join [ "../foo" ]
=> <error>
```

:::
