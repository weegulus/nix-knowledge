+++
name = "nixpkgs-man-build-helpers-fetchers-fetchfromhuggingface"
description = "nixpkgs manual, build-helpers/fetchers.chapter.md: `fetchFromHuggingFace` -- `fetchFromHuggingFace` fetches repositories from Hugging Face Hub."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fetchfromhuggingface

## `fetchFromHuggingFace` {#fetchfromhuggingface}

`fetchFromHuggingFace` fetches repositories from Hugging Face Hub. It expects
`repoId`, exactly one of `rev` or `tag`, and `hash`.

`repoId` must be in the form `repo` or `owner/repo`, so repositories such as
`gpt2` work as well.

::: {.example #ex-fetchfromhuggingface}
