---
source: cairns/nixos-man-configuration-profiles-perlless.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles-perlless

> NixOS manual, configuration/profiles/perlless.section.md: Perlless -- Render your system completely perlless (i.e.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles/perlless.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-perlless

# Perlless {#sec-perlless}

Render your system completely perlless (i.e. without the perl interpreter). This
includes a mechanism so that your build fails if it contains a Nix store path
that references the string "perl".

## Related cairns

- [[nix-reference]]
