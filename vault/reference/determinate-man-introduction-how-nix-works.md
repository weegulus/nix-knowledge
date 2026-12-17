---
source: cairns/determinate-man-introduction-how-nix-works.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-introduction-how-nix-works

> determinate 3.24.5-main.59ec5e4 manual, introduction.md: How Nix works -- Nix is a _purely functional package manager_.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/introduction.md`

## How Nix works

Nix is a _purely functional package manager_.  This means that it
treats packages like values in a purely functional programming language
— packages are built by functions that don’t have
side-effects, and they never change after they have been built.  Nix
stores packages in the _Nix store_, usually the directory
`/nix/store`, where each package has its own unique subdirectory such
as

    /nix/store/q06x3jll2yfzckz2bzqak089p43ixkkq-firefox-33.1/

where `q06x3jll2yfz…` is a unique identifier for the package that
captures all its dependencies (it’s a cryptographic hash of the
package’s build dependency graph).  This enables many powerful
features.

## Related cairns

- [[nix-reference]]
