---
source: cairns/nixpkgs-man-build-helpers-testers-testequalarrayormap.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-testequalarrayormap

> nixpkgs manual, build-helpers/testers.chapter.md: `testEqualArrayOrMap` -- Check that bash arrays (including associative arrays, referred to as "maps") are populated correctly.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-testEqualArrayOrMap

## `testEqualArrayOrMap` {#tester-testEqualArrayOrMap}

Check that bash arrays (including associative arrays, referred to as "maps") are populated correctly.

This can be used to ensure setup hooks are registered in a certain order, or to write unit tests for shell functions which transform arrays.

:::{.example #ex-testEqualArrayOrMap-test-function-add-cowbell}

## Related cairns

- [[nix-reference]]
