+++
name = "nix-lib-path-subpath-normalise"
description = "lib.path.subpath.normalise -- Normalise a subpath."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-subpath-normalise"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.subpath.normalise

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:810` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/subpath/normalise/

Normalise a subpath. Throw an error if the subpath isn't [valid](#function-library-lib.path.subpath.isValid).

- Limit repeating `/` to a single one.

- Remove redundant `.` components.

- Remove trailing `/` and `/.`.

- Add leading `./`.

Laws:

- Idempotency - normalising multiple times gives the same result:

      subpath.normalise (subpath.normalise p) == subpath.normalise p

- Uniqueness - there's only a single normalisation for the paths that lead to the same file system node:

      subpath.normalise p != subpath.normalise q -> $(realpath ${p}) != $(realpath ${q})

- Don't change the result when [appended](#function-library-lib.path.append) to a Nix path value:

      append base p == append base (subpath.normalise p)

- Don't change the path according to `realpath`:

      $(realpath ${p}) == $(realpath ${subpath.normalise p})

- Only error on [invalid subpaths](#function-library-lib.path.subpath.isValid):

      builtins.tryEval (subpath.normalise p)).success == subpath.isValid p

# Inputs

`subpath`

: The subpath string to normalise

# Type

```
subpath.normalise :: String -> String
```

# Examples
:::{.example}
## `subpath.normalise` usage example

```nix
# limit repeating `/` to a single one
subpath.normalise "foo//bar"
=> "./foo/bar"

# remove redundant `.` components
subpath.normalise "foo/./bar"
=> "./foo/bar"

# add leading `./`
subpath.normalise "foo/bar"
=> "./foo/bar"

# remove trailing `/`
subpath.normalise "foo/bar/"
=> "./foo/bar"

# remove trailing `/.`
subpath.normalise "foo/bar/."
=> "./foo/bar"

# Return the current directory as `./.`
subpath.normalise "."
=> "./."

# error on `..` path components
subpath.normalise "foo/../bar"
=> <error>

# error on empty string
subpath.normalise ""
=> <error>

# error on absolute path
subpath.normalise "/foo"
=> <error>
```

:::
