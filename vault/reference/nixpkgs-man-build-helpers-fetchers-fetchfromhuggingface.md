---
source: cairns/nixpkgs-man-build-helpers-fetchers-fetchfromhuggingface.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-fetchfromhuggingface

> nixpkgs manual, build-helpers/fetchers.chapter.md: `fetchFromHuggingFace` -- `fetchFromHuggingFace` fetches repositories from Hugging Face Hub.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fetchfromhuggingface

## `fetchFromHuggingFace` {#fetchfromhuggingface}

`fetchFromHuggingFace` fetches repositories from Hugging Face Hub. It expects
`repoId`, exactly one of `rev` or `tag`, and `hash`.

`repoId` must be in the form `repo` or `owner/repo`, so repositories such as
`gpt2` work as well.

::: {.example #ex-fetchfromhuggingface}

## Related cairns

- [[nix-reference]]
