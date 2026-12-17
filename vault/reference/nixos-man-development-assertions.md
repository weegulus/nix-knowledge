---
source: cairns/nixos-man-development-assertions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-assertions

> NixOS manual, development/assertions.section.md: Warnings and Assertions -- When configuration problems are detectable in a module, it is a good idea to write an assertion or warning.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/assertions.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-assertions

# Warnings and Assertions {#sec-assertions}

When configuration problems are detectable in a module, it is a good idea to write an assertion or warning. Doing so provides clear feedback to the user and prevents errors after the build.

Although Nix has the `abort` and `builtins.trace` [functions](https://nixos.org/nix/manual/#ssec-builtins) to perform such tasks, they are not ideally suited for NixOS modules. Instead of these functions, you can declare your warnings and assertions using the NixOS module system.

## Related cairns

- [[nix-reference]]
