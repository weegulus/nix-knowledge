---
source: cairns/nixpkgs-man-build-helpers-fetchers-fetching-a-model-repository-from-hugging-face.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-fetching-a-model-repository-from-hugging-face

> nixpkgs manual, build-helpers/fetchers.chapter.md: Fetching a model repository from Hugging Face --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`

# Fetching a model repository from Hugging Face

```nix
fetchFromHuggingFace {
  repoId = "hf-internal-testing/tiny-random-gpt2";
  rev = "71034c5d8bde858ff824298bdedc65515b97d2b9";
  backend = "lfs";
  hash = "sha256-8K9B/C62GW5lXC0c8QQpQ9QAE1UMoG+kYqvGhnWIp64=";
}
```

:::

The optional `repoType` argument selects which Hugging Face Hub repository type
to use:

- `"model"` (default) fetches from `https://huggingface.co/<repo-id>`
- `"dataset"` fetches from `https://huggingface.co/datasets/<repo-id>`
- `"space"` fetches from `https://huggingface.co/spaces/<repo-id>`

To use a different Hugging Face Hub instance, use `domain`
(defaults to `"huggingface.co"`).

The optional `backend` argument defaults to `"xet"`. Because the Xet backend is
not implemented yet, callers must currently set `backend = "lfs"`, which uses
`fetchgit` with Git LFS enabled and defaults `fetchSubmodules` to `false`.
`rootDir`, `sparseCheckout`, and low-level `fetchgit` options such as
`deepClone`, `fetchTags`, `leaveDotGit`, and `branchName` are also supported.

## Related cairns

- [[nix-reference]]
