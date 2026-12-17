---
source: cairns/nixpkgs-man-build-helpers-fetchers-fetchfromgitea-fetchfromforgejo-and-fetchfromcodeb-60a89b.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-fetchfromgitea-fetchfromforgejo-and-fetchfromcodeb-60a89b

> nixpkgs manual, build-helpers/fetchers.chapter.md: `fetchFromGitea`, `fetchFromForgejo` and `fetchFromCodeberg` -- `fetchFromGitea`, also aliased to `fetchFromForgejo`, expects five arguments.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fetchfromgitea

## `fetchFromGitea`, `fetchFromForgejo` and `fetchFromCodeberg` {#fetchfromgitea}

`fetchFromGitea`, also aliased to `fetchFromForgejo`, expects five arguments. `domain` is the Gitea/Forgejo server name. `owner` is a string corresponding to the user or organization that controls this repository. `repo` corresponds to the name of the software repository. These are located at the top of every Gitea/Forgejo HTML page as `owner`/`repo`. `rev` corresponds to the Git commit hash or tag (e.g `v1.0`) that will be downloaded from Git. Finally, `hash` corresponds to the hash of the extracted directory. Again, other hash algorithms are also available but `hash` is currently preferred.

As <codeberg.org> is currently the most popular public Forgejo server, the `fetchFromCodeberg` fetcher is also available, which pre-fills the `domain` attribute.

## Related cairns

- [[nix-reference]]
