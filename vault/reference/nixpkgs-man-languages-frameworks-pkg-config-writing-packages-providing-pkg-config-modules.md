---
source: cairns/nixpkgs-man-languages-frameworks-pkg-config-writing-packages-providing-pkg-config-modules.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-pkg-config-writing-packages-providing-pkg-config-modules

> nixpkgs manual, languages-frameworks/pkg-config.section.md: Writing packages providing pkg-config modules -- Packages should set `meta.pkgConfigModules` with the list of package config modules they provide.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/pkg-config.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#pkg-config-writing-packages

## Writing packages providing pkg-config modules {#pkg-config-writing-packages}

Packages should set `meta.pkgConfigModules` with the list of package config modules they provide.
They should also use `testers.hasPkgConfigModules` to check that the final built package matches that list,
and optionally check that the pkgconf modules' version metadata matches the derivation's.
Additionally, the [`validatePkgConfig` setup hook](https://nixos.org/manual/nixpkgs/stable/#validatepkgconfig) will do extra checks on to-be-installed pkg-config modules.

A good example of all these things is miniz:

```nix
{ pkg-config, testers, ... }:

stdenv.mkDerivation (finalAttrs: {
  # ...

  nativeBuildInputs = [
    pkg-config
    validatePkgConfig
  ];

  passthru.tests.pkg-config = testers.hasPkgConfigModules {
    package = finalAttrs.finalPackage;
    versionCheck = true;
  };

  meta = {
    # ...
    pkgConfigModules = [ "miniz" ];
  };
})
```

## Related cairns

- [[nix-reference]]
