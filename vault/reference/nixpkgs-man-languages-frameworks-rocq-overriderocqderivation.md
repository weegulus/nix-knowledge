---
source: cairns/nixpkgs-man-languages-frameworks-rocq-overriderocqderivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rocq-overriderocqderivation

> nixpkgs manual, languages-frameworks/rocq.section.md: `overrideRocqDerivation` -- The `overrideRocqDerivation` function lets you easily change arguments to `mkRocqDerivation`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rocq.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#rocq-overrideRocqDerivation

### `overrideRocqDerivation` {#rocq-overrideRocqDerivation}

The `overrideRocqDerivation` function lets you easily change arguments to `mkRocqDerivation`.  These arguments are described in [](#rocq-packages-attribute-sets-rocqpackages).

For example, here is how you could locally add a new release of the `multinomials` library, and set the `defaultVersion` to use this release:

```nix
rocqPackages.lib.overrideRocqDerivation {
  defaultVersion = "2.0";
  release."2.0".hash = "sha256-czoP11rtrIM7+OLdMisv2EF7n/IbGuwFxHiPtg3qCNM=";
} rocqPackages.multinomials
```

## Related cairns

- [[nix-reference]]
