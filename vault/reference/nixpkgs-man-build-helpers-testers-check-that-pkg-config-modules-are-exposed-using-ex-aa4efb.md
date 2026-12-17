---
source: cairns/nixpkgs-man-build-helpers-testers-check-that-pkg-config-modules-are-exposed-using-ex-aa4efb.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-check-that-pkg-config-modules-are-exposed-using-ex-aa4efb

> nixpkgs manual, build-helpers/testers.chapter.md: Check that `pkg-config` modules are exposed using explicit module names --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check that `pkg-config` modules are exposed using explicit module names

```nix
{
  passthru.tests.pkg-config = testers.hasPkgConfigModules {
    package = finalAttrs.finalPackage;
    moduleNames = [ "libfoo" ];
  };
}
```

:::

## Related cairns

- [[nix-reference]]
