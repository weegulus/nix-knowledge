+++
name = "nix-lib-path-append"
description = "lib.path.append -- Append a subpath string to a path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-append"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.append

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:232` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/append/

Append a subpath string to a path.

Like `path + ("/" + string)` but safer, because it errors instead of returning potentially surprising results.
More specifically, it checks that the first argument is a [path value type](https://nixos.org/manual/nix/stable/language/values.html#type-path"),
and that the second argument is a [valid subpath string](#function-library-lib.path.subpath.isValid).

Laws:

- Not influenced by subpath [normalisation](#function-library-lib.path.subpath.normalise):

      append p s == append p (subpath.normalise s)

# Inputs

`path`

: The absolute path to append to

`subpath`

: The subpath string to append

# Type

```
append :: Path -> String -> Path
```

# Examples
:::{.example}
## `append` usage example

```nix
append /foo "bar/baz"
=> /foo/bar/baz

# subpaths don't need to be normalised
append /foo "./bar//baz/./"
=> /foo/bar/baz

# can append to root directory
append /. "foo/bar"
=> /foo/bar

# first argument needs to be a path value type
append "/foo" "bar"
=> <error>

# second argument needs to be a valid subpath string
append /foo /bar
=> <error>
append /foo ""
=> <error>
append /foo "/bar"
=> <error>
append /foo "../bar"
=> <error>
```

:::
