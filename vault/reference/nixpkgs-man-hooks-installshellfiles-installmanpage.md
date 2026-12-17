---
source: cairns/nixpkgs-man-hooks-installshellfiles-installmanpage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installshellfiles-installmanpage

> nixpkgs manual, hooks/installShellFiles.section.md: `installManPage` -- The `installManPage` function takes one or more paths to manpages to install.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installShellFiles.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installshellfiles-installmanpage

## `installManPage` {#installshellfiles-installmanpage}

The `installManPage` function takes one or more paths to manpages to install.

The manpages must have a section suffix, and may optionally be compressed (with
`.gz` suffix). This function will place them into the correct
`share/man/man<section>/` directory in [`outputMan`](#outputman).

## Related cairns

- [[nix-reference]]
