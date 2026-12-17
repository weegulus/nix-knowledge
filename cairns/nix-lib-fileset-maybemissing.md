+++
name = "nix-lib-fileset-maybemissing"
description = "lib.fileset.maybeMissing -- Create a file set from a path that may or may not exist: - If the path does exist, the path is coerced to a file set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fileset-maybemissing"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fileset.maybeMissing

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fileset/default.nix:186` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fileset/maybeMissing/

Create a file set from a path that may or may not exist:
- If the path does exist, the path is [coerced to a file set](#sec-fileset-path-coercion).
- If the path does not exist, a file set containing no files is returned.

# Inputs

`path`

: 1\. Function argument

# Type

```
maybeMissing :: Path -> FileSet
```

# Examples
:::{.example}
## `lib.fileset.maybeMissing` usage example

```nix
# All files in the current directory, but excluding main.o if it exists
difference ./. (maybeMissing ./main.o)
```

:::
