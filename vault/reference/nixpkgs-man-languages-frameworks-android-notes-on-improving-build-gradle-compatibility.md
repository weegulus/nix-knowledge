---
source: cairns/nixpkgs-man-languages-frameworks-android-notes-on-improving-build-gradle-compatibility.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-android-notes-on-improving-build-gradle-compatibility

> nixpkgs manual, languages-frameworks/android.section.md: Notes on improving build.gradle compatibility -- Ensure that your buildToolsVersion and ndkVersion match what is declared in androidenv.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/android.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#notes-on-improving-build.gradle-compatibility

## Notes on improving build.gradle compatibility {#notes-on-improving-build.gradle-compatibility}

Ensure that your buildToolsVersion and ndkVersion match what is declared in androidenv.
If you are using cmake, make sure its declared version is correct too.

Otherwise, you may get cryptic errors from aapt2 and the Android Gradle plugin warning
that it cannot install the build tools because the SDK directory is not writable.

```gradle
android {
    buildToolsVersion "30.0.3"
    ndkVersion = "22.0.7026061"
    externalNativeBuild {
        cmake {
            version "3.10.2"
        }
    }
}

```

## Related cairns

- [[nix-reference]]
