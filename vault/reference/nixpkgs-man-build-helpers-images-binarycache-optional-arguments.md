---
source: cairns/nixpkgs-man-build-helpers-images-binarycache-optional-arguments.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-binarycache-optional-arguments

> nixpkgs manual, build-helpers/images/binarycache.section.md: Optional arguments -- `compression` (`"none"` or `"xz"` or `"zstd"`; _optional_) : The compression algorithm to use.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/binarycache.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-binary-cache-arguments

## Optional arguments {#sec-pkgs-binary-cache-arguments}

`compression` (`"none"` or `"xz"` or `"zstd"`; _optional_)

: The compression algorithm to use.

  _Default value:_ `zstd`.

::: {.note}
This function is meant for advanced use cases.
The more idiomatic way to work with flat-file binary caches is via the [nix-copy-closure](https://nixos.org/manual/nix/stable/command-ref/nix-copy-closure.html) command.
You may also want to consider [dockerTools](#sec-pkgs-dockerTools) for your containerization needs.
:::

[]{#sec-pkgs-binary-cache-example}
:::{.example #ex-mkbinarycache-copying-package-closure}

## Related cairns

- [[nix-reference]]
