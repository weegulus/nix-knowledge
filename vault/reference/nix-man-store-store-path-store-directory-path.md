---
source: cairns/nix-man-store-store-path-store-directory-path.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-store-path-store-directory-path

> nix 2.35.6+jobserver (live) manual, store/store-path.md: Store Directory Path -- Every [Nix store] has a store directory path.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-path.md`
url: https://nix.dev/manual/nix/latest/store/store-path.html

## Store Directory Path

Every [Nix store] has a store directory path.
This is an absolute, lexically canonical (not containing any `..`, `.`, or similar) path which points to the directory where all store objects are to be found.

[Nix store]: ./index.md

> **Note**
>
> The store directory defaults to `/nix/store`, but is in principle arbitrary.

## Related cairns

- [[nix-reference]]
