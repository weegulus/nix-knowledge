+++
name = "nixpkgs-man-build-helpers-testers-check-that-config-cmake-modules-are-exposed-using-7067e4"
description = "nixpkgs manual, build-helpers/testers.chapter.md: Check that `*config.cmake` modules are exposed using explicit module names --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check that `*config.cmake` modules are exposed using explicit module names

```nix
{
  passthru.tests.cmake-config = testers.hasCmakeConfigModules {
    package = finalAttrs.finalPackage;
    moduleNames = [ "Foo" ];
  };
}
```

:::
