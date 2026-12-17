---
source: cairns/nixos-man-development-bootspec-external-bootloaders.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-bootspec-external-bootloaders

> NixOS manual, development/bootspec.chapter.md: External bootloaders -- It is possible to enable your own bootloader through `boot.loader.external.installHook` which can wrap an existing bootloader.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/bootspec.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-bootspec-external-bootloaders

## External bootloaders {#sec-bootspec-external-bootloaders}

It is possible to enable your own bootloader through [`boot.loader.external.installHook`](options.html#opt-boot.loader.external.installHook) which can wrap an existing bootloader.

Currently, there is no good story to compose existing bootloaders to enrich their features, e.g. SecureBoot, etc.
It will be necessary to reimplement or reuse existing parts.

## Related cairns

- [[nix-reference]]
