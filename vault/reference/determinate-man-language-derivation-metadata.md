---
source: cairns/determinate-man-language-derivation-metadata.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-language-derivation-metadata

> determinate 3.24.5-main.59ec5e4 manual, language/derivation-metadata.md: Derivation metadata -- Note This feature is only available if the `provenance` experimental feature is enabled.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/language/derivation-metadata.md`

# Derivation metadata

> **Note**
>
> This feature is only available if the [`provenance` experimental feature](@docroot@/development/experimental-features.md#xp-feature-provenance) is enabled.

[`builtins.derivationWithMeta`](./builtins.md#builtins-derivationWithMeta) works like [`derivation`](./derivations.md) but with the important difference that it accepts an extra `__meta` attribute.
Nix stores the contents of `__meta` in the provenance of the derivation and of any outputs that Nix builds from it.
You can use it to record information such as a package's description, license, or maintainers alongside the store paths it produces, without changing things like the derivation's hash or the output store path.

## Related cairns

- [[nix-reference]]
