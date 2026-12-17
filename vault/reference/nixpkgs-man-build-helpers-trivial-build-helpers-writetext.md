---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-writetext.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-writetext

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: `writeText` -- Write a text file to the Nix store `writeText` takes the following arguments: a string.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeText

### `writeText` {#trivial-builder-writeText}

Write a text file to the Nix store

`writeText` takes the following arguments:
a string.

`name` (String)

: The name used in the Nix store path.

`text` (String)

: The contents of the file.

The store path will include the name, and it will be a file.

::: {.example #ex-writeText}

## Related cairns

- [[nix-reference]]
