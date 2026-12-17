---
source: cairns/nixpkgs-man-languages-frameworks-gradle.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-gradle

> nixpkgs manual, languages-frameworks/gradle.section.md: Gradle -- Gradle is a popular build tool for Java/Kotlin.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/gradle.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#gradle

# Gradle {#gradle}

Gradle is a popular build tool for Java/Kotlin. Gradle itself doesn't
currently provide tools to make dependency resolution reproducible, so
nixpkgs has a proxy designed for intercepting Gradle web requests to
record dependencies so they can be restored in a reproducible fashion.

## Related cairns

- [[nix-reference]]
