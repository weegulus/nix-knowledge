---
source: cairns/nix-lib-sources-commitidfromgitrepo.md
tags: [nix-ref-generated, nix-ref-lib, lib-sources-commitidfromgitrepo, lib-commitidfromgitrepo]
type: reference
status: active
verified: 2026-12-08
---

> lib.sources.commitIdFromGitRepo -- Get the commit id of a git repo.

# lib.sources.commitIdFromGitRepo

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/sources.nix:324` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.commitIdFromGitRepo`

noogle: https://noogle.dev/f/lib/sources/commitIdFromGitRepo/

Get the commit id of a git repo.

# Inputs

`path`

: 1\. Function argument

# Examples
:::{.example}
## `commitIdFromGitRepo` usage example

```nix
commitIdFromGitRepo <nixpkgs/.git>
```

:::

## Related cairns

- [[nix-reference]]
