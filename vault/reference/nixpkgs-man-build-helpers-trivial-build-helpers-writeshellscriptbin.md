---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-writeshellscriptbin.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-writeshellscriptbin

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: `writeShellScriptBin` -- Write a Bash script to a "bin" subdirectory of a directory in the Nix store.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeShellScriptBin

### `writeShellScriptBin` {#trivial-builder-writeShellScriptBin}

Write a Bash script to a "bin" subdirectory of a directory in the Nix store.

`writeShellScriptBin` takes the following arguments:

`name` (String)

: The name used in the Nix store path and within the file generated under the store path.

`text` (String)

: The contents of the file.

The file's contents will be put into `/nix/store/<store path>/bin/<name>`.
The store path will include the name, and it will be a directory.

This function is a combination of [](#trivial-builder-writeShellScript) and [](#trivial-builder-writeScriptBin).

::: {.example #ex-writeShellScriptBin}

## Related cairns

- [[nix-reference]]
