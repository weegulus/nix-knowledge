+++
name = "nix-lib-fileset-gittracked"
description = "lib.fileset.gitTracked -- Create a file set containing all Git-tracked files in a repository."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-gittracked"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.gitTracked

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:939` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/gitTracked/

Create a file set containing all [Git-tracked files](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) in a repository.

This function behaves like [`gitTrackedWith { }`](#function-library-lib.fileset.gitTrackedWith) - using the defaults.

# Inputs

`path`

: The [path](https://nixos.org/manual/nix/stable/language/values#type-path) to the working directory of a local Git repository.
  This directory must contain a `.git` file or subdirectory.

# Type

```
gitTracked :: Path -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.gitTracked` usage example

```nix
# Include all files tracked by the Git repository in the current directory
gitTracked ./.

# Include only files tracked by the Git repository in the parent directory
# that are also in the current directory
intersection ./. (gitTracked ../.)
```

:::
