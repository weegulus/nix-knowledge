---
source: cairns/nixpkgs-man-languages-frameworks-cosmic-adding-custom-wrapper-arguments.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-cosmic-adding-custom-wrapper-arguments

> nixpkgs manual, languages-frameworks/cosmic.section.md: Adding custom wrapper arguments -- You can pass additional arguments to the wrapper using `libcosmicAppWrapperArgs` in the `preFixup` hook:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/cosmic.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-cosmic-custom-wrapper-args

### Adding custom wrapper arguments {#ssec-cosmic-custom-wrapper-args}

You can pass additional arguments to the wrapper using `libcosmicAppWrapperArgs` in the `preFixup` hook:

```nix
{
  lib,
  rustPlatform,
  libcosmicAppHook,
}:
rustPlatform.buildRustPackage {
  # ...
  preFixup = ''
    libcosmicAppWrapperArgs+=(--set-default ENVIRONMENT_VARIABLE VALUE)
  '';
  # ...
}
```

## Related cairns

- [[nix-reference]]
