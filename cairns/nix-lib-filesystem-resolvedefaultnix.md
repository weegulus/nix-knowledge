+++
name = "nix-lib-filesystem-resolvedefaultnix"
description = "lib.filesystem.resolveDefaultNix -- Append `/default.nix` if the passed path is a directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-resolvedefaultnix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.resolveDefaultNix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/filesystem.nix:480` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/filesystem/resolveDefaultNix/

Append `/default.nix` if the passed path is a directory.

# Inputs

A single argument which can be a [path](https://nix.dev/manual/nix/stable/language/types#type-path) value or a string containing an absolute path.

# Output

If the input refers to a directory that exists, the output is that same path with `/default.nix` appended.
Furthermore, if the input is a string that ends with `/`, `default.nix` is appended to it.
Otherwise, the input is returned unchanged.

# Type

```
resolveDefaultNix :: (Path | String) -> (Path | String)
```

# Examples
:::{.example}
## `lib.filesystem.resolveDefaultNix` usage example

This expression checks whether `a` and `b` refer to the same locally available Nix file path.

```nix
resolveDefaultNix a == resolveDefaultNix b
```

For instance, if `a` is `/some/dir` and `b` is `/some/dir/default.nix`, and `/some/dir/` exists, the expression evaluates to `true`, despite `a` and `b` being different references to the same Nix file.
