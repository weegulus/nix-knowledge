---
source: cairns/nixpkgs-man-languages-frameworks-qt.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-qt

> nixpkgs manual, languages-frameworks/qt.section.md: Qt -- Writing Nix expressions for Qt libraries and applications is largely similar to that for other C++ software.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/qt.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-language-qt

# Qt {#sec-language-qt}

Writing Nix expressions for Qt libraries and applications is largely similar to that for other C++ software.
This section assumes some knowledge of the latter.

The major caveat with Qt applications is that Qt uses a plugin system to load additional modules at runtime.
In Nixpkgs, we wrap Qt applications to inject environment variables telling Qt where to discover the required plugins and QML modules.

This effectively makes the runtime dependencies pure and explicit at build-time, at the cost of introducing
an extra indirection.

## Related cairns

- [[nix-reference]]
