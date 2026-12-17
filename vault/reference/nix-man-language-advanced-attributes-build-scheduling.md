---
source: cairns/nix-man-language-advanced-attributes-build-scheduling.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-language-advanced-attributes-build-scheduling

> nix 2.35.6+jobserver (live) manual, language/advanced-attributes.md: Build scheduling -- - [`preferLocalBuild`]\ If this attribute is set to `true` and distributed building is enabled, then, if possible, the derivation will be built locally inste...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/advanced-attributes.md`
url: https://nix.dev/manual/nix/latest/language/advanced-attributes.html

## Build scheduling

  - [`preferLocalBuild`]{#adv-attr-preferLocalBuild}\
    If this attribute is set to `true` and [distributed building is enabled](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-builders), then, if possible, the derivation will be built locally instead of being forwarded to a remote machine.
    This is useful for derivations that are cheapest to build locally.

  - [`allowSubstitutes`]{#adv-attr-allowSubstitutes}\
    If this attribute is set to `false`, then Nix will always build this derivation (locally or remotely); it will not try to substitute its outputs.
    This is useful for derivations that are cheaper to build than to substitute.

    This attribute can be ignored by setting [`always-allow-substitutes`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-always-allow-substitutes) to `true`.

    > **Note**
    >
    > If set to `false`, the [`builder`] should be able to run on the system type specified in the [`system` attribute](./derivations.md#attr-system), since the derivation cannot be substituted.

    [`builder`]: ./derivations.md#attr-builder

- [`requiredSystemFeatures`]{#adv-attr-requiredSystemFeatures}\
  If a derivation has the `requiredSystemFeatures` attribute, then Nix will only build it on a machine that has the corresponding features set in its [`system-features` configuration](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-system-features).

  For example, setting

  ```nix
  requiredSystemFeatures = [ "kvm" ];
  ```

  ensures that the derivation can only be built on a machine with the `kvm` feature.

## Related cairns

- [[nix-reference]]
