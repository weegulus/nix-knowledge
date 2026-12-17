---
source: cairns/nixpkgs-man-languages-frameworks-dotnet-dotnet-sdk-vs-dotnetcorepackages-sdk.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-dotnet-dotnet-sdk-vs-dotnetcorepackages-sdk

> nixpkgs manual, languages-frameworks/dotnet.section.md: dotnet-sdk vs dotnetCorePackages.sdk -- The `dotnetCorePackages.sdk_X_Y` is preferred over the old dotnet-sdk as both major and minor version are very important for a dotnet environment.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/dotnet.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#dotnet-sdk-vs-dotnetcorepackages.sdk

## dotnet-sdk vs dotnetCorePackages.sdk {#dotnet-sdk-vs-dotnetcorepackages.sdk}

The `dotnetCorePackages.sdk_X_Y` is preferred over the old dotnet-sdk as both major and minor version are very important for a dotnet environment. If a given minor version isn't present (or was changed), then this will likely break your ability to build a project.

## Related cairns

- [[nix-reference]]
