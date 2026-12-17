---
source: cairns/nixos-man-development-nixos-tests.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-nixos-tests

> NixOS manual, development/nixos-tests.chapter.md: NixOS Tests -- When you add some feature to NixOS, you should write a test for it.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/nixos-tests.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-tests

# NixOS Tests {#sec-nixos-tests}

When you add some feature to NixOS, you should write a test for it.
NixOS tests are kept in the directory `nixos/tests`, and are executed
(using Nix) by a testing framework that automatically starts one or more
virtual machines containing the NixOS system(s) required for the test.

## Related cairns

- [[nix-reference]]
