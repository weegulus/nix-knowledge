---
source: cairns/nixpkgs-man-languages-frameworks-hy-installation-without-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-hy-installation-without-packages

> nixpkgs manual, languages-frameworks/hy.section.md: Installation without packages -- You can install `hy` via nix-env or by adding it to `configuration.nix` by referring to it as a `hy` attribute.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/hy.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installation-without-packages

### Installation without packages {#installation-without-packages}

You can install `hy` via nix-env or by adding it to `configuration.nix` by referring to it as a `hy` attribute. This kind of installation adds `hy` to your environment and it successfully works with `python3`.

::: {.caution}
Packages that are installed with your python derivation, are not accessible by `hy` this way.
:::

## Related cairns

- [[nix-reference]]
