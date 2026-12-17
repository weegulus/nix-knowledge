---
source: cairns/nixpkgs-man-languages-frameworks-dotnet-dependencies-on-sdk-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-dotnet-dependencies-on-sdk-packages

> nixpkgs manual, languages-frameworks/dotnet.section.md: Dependencies on SDK packages -- If `deps.json` contains `Microsoft.{NETCore,AspNetCore,WindowsDesktop}.App.Ref`, a warning will be produced in evaluation.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/dotnet.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#dependencies-on-sdk-packages

## Dependencies on SDK packages {#dependencies-on-sdk-packages}

If `deps.json` contains `Microsoft.{NETCore,AspNetCore,WindowsDesktop}.App.Ref`, a warning will be produced in evaluation.
This is to prevent references to version-dependent packages that should be referenced from an SDK.
Using the SDK package allows the runtime to be upgraded without breaking the dependent package.

Sometimes packages from multiple SDKs are needed to build a dependent package.
This can be accomplished without requiring both SDKs as build inputs, by doing something like:

```nix
buildDotnetModule {
  dotnet-sdk =
    with dotnetCorePackages;
    sdk_10_0
    // {
      inherit
        (combinePackages [
          sdk_10_0
          sdk_8_0
        ])
        packages
        targetPackages
        ;
    };
}
```

This will create a new SDK based on 10.0, with packages from both 10.0 and 8.0.

If you need to disable the warning, you can do:

```nix
buildDotnetModule.override ({
  addNuGetDeps = dotnetCorePackages.addNuGetDeps.override {
    fetchNupkg = dotnetCorePackages.fetchNupkg.override { allowSdkPackages = true; };
  };
})
```

## Related cairns

- [[nix-reference]]
