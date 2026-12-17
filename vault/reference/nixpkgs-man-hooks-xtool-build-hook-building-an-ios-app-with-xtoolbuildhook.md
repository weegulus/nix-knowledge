---
source: cairns/nixpkgs-man-hooks-xtool-build-hook-building-an-ios-app-with-xtoolbuildhook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-xtool-build-hook-building-an-ios-app-with-xtoolbuildhook

> nixpkgs manual, hooks/xtool-build-hook.section.md: Building an iOS app with `xtoolBuildHook` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/xtool-build-hook.section.md`

# Building an iOS app with `xtoolBuildHook`

```nix
{
  stdenv,
  fetchFromGitHub,
  fetchSwiftPMDeps,
  swiftpm,
  xtoolBuildHook,
}:

stdenv.mkDerivation (finalAttrs: {
  pname = "some-ios-app";
  version = "1.0";

  src = fetchFromGitHub {
    owner = "JohnSwift";
    repo = "SomeApp";
    tag = finalAttrs.version;
    hash = "...";
  };

  swiftpmDeps = fetchSwiftPMDeps {
    inherit (finalAttrs) pname version src;
    hash = "...";
  };

  nativeBuildInputs = [
    xtoolBuildHook
    swiftpm
  ];
})
```
:::

## Related cairns

- [[nix-reference]]
