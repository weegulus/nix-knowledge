+++
name = "nix-lib-fileset-tosource"
description = "lib.fileset.toSource -- Add the local files contained in `fileset` to the store as a single store path rooted at `root`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-tosource"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.toSource

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:418` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/toSource/

Add the local files contained in `fileset` to the store as a single [store path](https://nixos.org/manual/nix/stable/glossary#gloss-store-path) rooted at `root`.

The result is the store path as a string-like value, making it usable e.g. as the `src` of a derivation, or in string interpolation:
```nix
stdenv.mkDerivation {
  src = lib.fileset.toSource { ... };
  # ...
}
```

The name of the store path is always `source`.

# Inputs

Takes an attribute set with the following attributes

`root` (Path; _required_)

: The local directory [path](https://nixos.org/manual/nix/stable/language/values.html#type-path) that will correspond to the root of the resulting store path.
  Paths in [strings](https://nixos.org/manual/nix/stable/language/values.html#type-string), including Nix store paths, cannot be passed as `root`.
  `root` has to be a directory.

  :::{.note}
  Changing `root` only affects the directory structure of the resulting store path, it does not change which files are added to the store.
  The only way to change which files get added to the store is by changing the `fileset` attribute.
  :::

`fileset` (FileSet; _required_)

: The file set whose files to import into the store.
  File sets can be created using other functions in this library.
  This argument can also be a path,
  which gets [implicitly coerced to a file set](#sec-fileset-path-coercion).

  :::{.note}
  If a directory does not recursively contain any file, it is omitted from the store path contents.
  :::

# Type

```
toSource :: {
  root :: Path,
  fileset :: FileSet,
} -> SourceLike
```

# Examples
:::{.example}
## `lib.fileset.toSource` usage example

```nix
# Import the current directory into the store
# but only include files under ./src
toSource {
  root = ./.;
  fileset = ./src;
}
=> "/nix/store/...-source"

# Import the current directory into the store
# but only include ./Makefile and all files under ./src
toSource {
  root = ./.;
  fileset = union
    ./Makefile
    ./src;
}
=> "/nix/store/...-source"

# Trying to include a file outside the root will fail
toSource {
  root = ./.;
  fileset = unions [
    ./Makefile
    ./src
    ../LICENSE
  ];
}
=> <error>

# The root needs to point to a directory that contains all the files
toSource {
  root = ../.;
  fileset = unions [
    ./Makefile
    ./src
    ../LICENSE
  ];
}
=> "/nix/store/...-source"

# The root has to be a local filesystem path
toSource {
  root = "/nix/store/...-source";
  fileset = ./.;
}
=> <error>
```

:::
