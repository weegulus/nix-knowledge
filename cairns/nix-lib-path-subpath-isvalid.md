+++
name = "nix-lib-path-subpath-isvalid"
description = "lib.path.subpath.isValid -- Whether a value is a valid subpath string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-subpath-isvalid"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.subpath.isValid

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:574` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/subpath/isValid/

Whether a value is a valid subpath string.

A subpath string points to a specific file or directory within an absolute base directory.
It is a stricter form of a relative path that excludes `..` components, since those could escape the base directory.

- The value is a string.

- The string is not empty.

- The string doesn't start with a `/`.

- The string doesn't contain any `..` path components.

# Inputs

`value`

: The value to check

# Type

```
subpath.isValid :: String -> Bool
```

# Examples
:::{.example}
## `subpath.isValid` usage example

```nix
# Not a string
subpath.isValid null
=> false

# Empty string
subpath.isValid ""
=> false

# Absolute path
subpath.isValid "/foo"
=> false

# Contains a `..` path component
subpath.isValid "../foo"
=> false

# Valid subpath
subpath.isValid "foo/bar"
=> true

# Doesn't need to be normalised
subpath.isValid "./foo//bar/"
=> true
```

:::
