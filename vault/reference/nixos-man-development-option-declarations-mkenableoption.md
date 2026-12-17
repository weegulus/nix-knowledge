---
source: cairns/nixos-man-development-option-declarations-mkenableoption.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-declarations-mkenableoption

> NixOS manual, development/option-declarations.section.md: `mkEnableOption` -- Creates an Option attribute set for a boolean value option i.e an option to be toggled on or off.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-declarations.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-option-declarations-util-mkEnableOption

### `mkEnableOption` {#sec-option-declarations-util-mkEnableOption}

Creates an Option attribute set for a boolean value option i.e an
option to be toggled on or off.

This function takes a single string argument, the name of the thing to be toggled.

The option's description is "Whether to enable \<name\>.".

For example:

::: {#ex-options-declarations-util-mkEnableOption-magic .example}

## Related cairns

- [[nix-reference]]
