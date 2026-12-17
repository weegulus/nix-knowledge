---
source: cairns/nixpkgs-man-languages-frameworks-android-using-predefined-android-package-compositions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-android-using-predefined-android-package-compositions

> nixpkgs manual, languages-frameworks/android.section.md: Using predefined Android package compositions -- In addition to composing an Android package set manually, it is also possible to use a predefined composition that contains a fairly complete set of Android...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/android.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#using-predefined-android-package-compositions

## Using predefined Android package compositions {#using-predefined-android-package-compositions}

In addition to composing an Android package set manually, it is also possible
to use a predefined composition that contains a fairly complete set of Android packages:

The following Nix expression can be used to deploy the entire SDK:

```nix
with import <nixpkgs> { };

androidenv.androidPkgs.androidsdk
```

It is also possible to use one plugin only:

```nix
with import <nixpkgs> { };

androidenv.androidPkgs.platform-tools
```

## Related cairns

- [[nix-reference]]
