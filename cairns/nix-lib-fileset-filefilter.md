+++
name = "nix-lib-fileset-filefilter"
description = "lib.fileset.fileFilter -- Filter a file set to only contain files matching some predicate."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-filefilter"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.fileFilter

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:806` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/fileFilter/

Filter a file set to only contain files matching some predicate.

# Inputs

`predicate`

: The predicate function to call on all files contained in given file set.
  A file is included in the resulting file set if this function returns true for it.

  This function is called with an attribute set containing these attributes:

  - `name` (String): The name of the file

  - `type` (String, one of `"regular"`, `"symlink"` or `"unknown"`): The type of the file.
    This matches result of calling [`builtins.readFileType`](https://nixos.org/manual/nix/stable/language/builtins.html#builtins-readFileType) on the file's path.

  - `hasExt` (String -> Bool): Whether the file has a certain file extension.
    `hasExt ext` is true only if `hasSuffix ".${ext}" name`.

    This also means that e.g. for a file with name `.gitignore`,
    `hasExt "gitignore"` is true.

  Other attributes may be added in the future.

`path`

: The path whose files to filter

# Type

```
fileFilter ::
  ({
    name :: String,
    type :: String,
    hasExt :: String -> Bool,
    ...
  } -> Bool)
  -> Path
  -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.fileFilter` usage example

```nix
# Include all regular `default.nix` files in the current directory
fileFilter (file: file.name == "default.nix") ./.

# Include all non-Nix files from the current directory
fileFilter (file: ! file.hasExt "nix") ./.

# Include all files that start with a "." in the current directory
fileFilter (file: hasPrefix "." file.name) ./.

# Include all regular files (not symlinks or others) in the current directory
fileFilter (file: file.type == "regular") ./.
```

:::
