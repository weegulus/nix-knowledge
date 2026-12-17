---
source: cairns/nixpkgs-man-languages-frameworks-android-using-androidenv-with-android-studio.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-android-using-androidenv-with-android-studio

> nixpkgs manual, languages-frameworks/android.section.md: Using androidenv with Android Studio -- Use the `android-studio-full` attribute for a very complete Android SDK, including system images:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/android.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#using-androidenv-with-android-studio

## Using androidenv with Android Studio {#using-androidenv-with-android-studio}

Use the `android-studio-full` attribute for a very complete Android SDK, including system images:

```nix
{ buildInputs = [ android-studio-full ]; }
```

This is identical to:

```nix
{ buildInputs = [ androidStudioPackages.stable.full ]; }
```

Alternatively, you can pass composeAndroidPackages to the `withSdk` passthrough:

```nix
{
  buildInputs = [
    (android-studio.withSdk (androidenv.composeAndroidPackages { includeNDK = true; }).androidsdk)
  ];
}
```

These will export `ANDROID_HOME` and `ANDROID_NDK_ROOT` to the SDK and NDK directories
in the specified Android build environment.

## Related cairns

- [[nix-reference]]
