+++
name = "nixpkgs-man-build-helpers-trivial-build-helpers-writetextdir"
description = "nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: `writeTextDir` -- Write a text file within a subdirectory of the Nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeTextDir

### `writeTextDir` {#trivial-builder-writeTextDir}

Write a text file within a subdirectory of the Nix store.

`writeTextDir` takes the following arguments:

`path` (String)

: The destination within the Nix store path under which to create the file.

`text` (String)

: The contents of the file.

The store path will be a directory.

::: {.example #ex-writeTextDir}
