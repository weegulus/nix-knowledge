---
source: cairns/nixpkgs-man-build-helpers-testers-check-that-config-cmake-modules-are-exposed-using-b08449.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-check-that-config-cmake-modules-are-exposed-using-b08449

> nixpkgs manual, build-helpers/testers.chapter.md: Check that `*config.cmake` modules are exposed using default values --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check that `*config.cmake` modules are exposed using default values

```nix
{
  passthru.tests.cmake-config = testers.hasCmakeConfigModules { package = finalAttrs.finalPackage; };

  meta.cmakeConfigModules = [ "Foo" ];
}
```

:::

<!-- Old anchor name so links still work -->
[]{#ex-hascmakeconfigmodules}
:::{.example #ex-hascmakeconfigmodules-explicitmodules}

## Related cairns

- [[nix-reference]]
