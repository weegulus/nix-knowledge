---
source: cairns/nixos-man-development-freeform-modules.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-freeform-modules

> NixOS manual, development/freeform-modules.section.md: Freeform modules -- Freeform modules allow you to define values for option paths that have not been declared explicitly.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/freeform-modules.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-freeform-modules

# Freeform modules {#sec-freeform-modules}

Freeform modules allow you to define values for option paths that have
not been declared explicitly. This can be used to add attribute-specific
types to what would otherwise have to be `attrsOf` options in order to
accept all attribute names.

This feature can be enabled by using the attribute `freeformType` to
define a freeform type. By doing this, all assignments without an
associated option will be merged using the freeform type and combined
into the resulting `config` set. Since this feature nullifies name
checking for entire option trees, it is only recommended for use in
submodules.

::: {#ex-freeform-module .example}

## Related cairns

- [[nix-reference]]
