+++
name = "nix-lib-path-splitroot"
description = "lib.path.splitRoot -- Split the filesystem root from a path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-splitroot"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.splitRoot

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:429` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/splitRoot/

Split the filesystem root from a [path](https://nixos.org/manual/nix/stable/language/values.html#type-path).
The result is an attribute set with these attributes:
- `root`: The filesystem root of the path, meaning that this directory has no parent directory.
- `subpath`: The [normalised subpath string](#function-library-lib.path.subpath.normalise) that when [appended](#function-library-lib.path.append) to `root` returns the original path.

Laws:
- [Appending](#function-library-lib.path.append) the `root` and `subpath` gives the original path:

      p ==
        append
          (splitRoot p).root
          (splitRoot p).subpath

- Trying to get the parent directory of `root` using [`dirOf`](https://nixos.org/manual/nix/stable/language/builtins.html#builtins-dirOf) returns `root` itself:

      dirOf (splitRoot p).root == (splitRoot p).root

# Inputs

`path`

: The path to split the root off of

# Type

```
splitRoot :: Path -> { root :: Path; subpath :: String; }
```

# Examples
:::{.example}
## `splitRoot` usage example

```nix
splitRoot /foo/bar
=> { root = /.; subpath = "./foo/bar"; }

splitRoot /.
=> { root = /.; subpath = "./."; }

# Nix neutralises `..` path components for all path values automatically
splitRoot /foo/../bar
=> { root = /.; subpath = "./bar"; }

splitRoot "/foo/bar"
=> <error>
```

:::
