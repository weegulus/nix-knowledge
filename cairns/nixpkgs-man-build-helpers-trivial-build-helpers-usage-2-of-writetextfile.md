+++
name = "nixpkgs-man-build-helpers-trivial-build-helpers-usage-2-of-writetextfile"
description = "nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage 2 of `writeTextFile` -- Write the string `Contents of File` to `/nix/store/<store path>`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Usage 2 of `writeTextFile`

Write the string `Contents of File` to `/nix/store/<store path>`.
See also the [](#trivial-builder-writeText) helper function.

```nix
writeTextFile {
  name = "my-file";
  text = ''
    Contents of File
  '';
}
```
:::

::: {.example #ex3-writeTextFile}
