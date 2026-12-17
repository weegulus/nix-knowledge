---
source: cairns/nixpkgs-man-languages-frameworks-pkg-config-within-nixpkgs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-pkg-config-within-nixpkgs

> nixpkgs manual, languages-frameworks/pkg-config.section.md: Within Nixpkgs -- A setup hook is bundled in the `pkg-config` package to bring a derivation's declared build inputs into the environment.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/pkg-config.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkg-config-usage-internal

### Within Nixpkgs {#sec-pkg-config-usage-internal}

A [setup hook](#setup-hook-pkg-config) is bundled in the `pkg-config` package to bring a derivation's declared build inputs into the environment.
This will populate environment variables like `PKG_CONFIG_PATH`, `PKG_CONFIG_PATH_FOR_BUILD`, and `PKG_CONFIG_PATH_HOST` based on:

 - how `pkg-config` itself is depended upon

 - how other dependencies are depended upon

For more details see the section on [specifying dependencies in general](#ssec-stdenv-dependencies).

Normal pkg-config commands to look up dependencies by name will then work with those environment variables defined by the hook.

## Related cairns

- [[nix-reference]]
