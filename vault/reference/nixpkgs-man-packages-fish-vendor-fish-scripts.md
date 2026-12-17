---
source: cairns/nixpkgs-man-packages-fish-vendor-fish-scripts.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-fish-vendor-fish-scripts

> nixpkgs manual, packages/fish.section.md: Vendor Fish scripts -- Any package may ship its own Fish completions, configuration snippets, and functions.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/fish.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-fish-vendor

## Vendor Fish scripts {#sec-fish-vendor}

Any package may ship its own Fish completions, configuration snippets, and
functions. Those should be installed to
`$out/share/fish/vendor_{completions,conf,functions}.d` respectively.

When the `programs.fish.enable` and
`programs.fish.vendor.{completions,config,functions}.enable` options from the
NixOS Fish module are set to true, those paths are symlinked in the current
system environment and are automatically loaded by Fish.

## Related cairns

- [[nix-reference]]
