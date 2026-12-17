---
source: cairns/nix-man-introduction.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-introduction

> nix 2.35.6+jobserver (live) manual, introduction.md: Introduction -- Nix is a _purely functional package manager_.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/introduction.md`
url: https://nix.dev/manual/nix/latest/introduction.html

# Introduction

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
