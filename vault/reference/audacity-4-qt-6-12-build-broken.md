---
source: cairns/audacity-4-qt-6-12-build-broken.md
tags: [audacity, qt, qt6, qmlcache, unity-build, nixpkgs, build-failure, hydra]
type: reference
status: migrated
verified: 2026-10-21
---

# audacity-4-qt-6-12-build-broken

> audacity 4.0.0 does not build against Qt 6.12.0 in nixos-unstable as of 2026-10-21 (generated qmlcache code hits an ambiguous 'Type'), and turning its unity build off only exposes a separate missing-include bug. Includes the two-step reproduction.

Measured 2026-10-21: the failing build log of the stock derivation was read, the exact source tarball nix used for the unity switch was read, and a no-unity variant was built to completion and its error read. Not verified: that hydra fails on it too (only that cache.nixos.org returned 404 for the stock output).

## The failure

`audacity-4.0.0` from `pkgs.audacity` fails in buildPhase at ninja step 1533 of 3046:

```
muse_extensions_qml_ExtensionErrorMessage_qml.cpp:27:19: error: reference to 'Type' is ambiguous
  candidate 1: 'enum class muse::extensions::Type'          (muse/framework/extensions/extensionstypes.h:88)
  candidate 2: 'struct QQmlPrivate::AOTLookupValidation::Type'  (qtdeclarative-6.12.0 .../qqmlprivate.h:1317)
```

The QML cache code Qt 6.12 generates uses a bare `Type`; Qt 6.12 added its own `Type` in `AOTLookupValidation`, and audacity's namespace is in scope because the target is a **unity build** (`Unity/unity_0_cxx.cxx` merges translation units). The Qt bump arrived with the 2026-10-21 nixpkgs update; audacity 4.0.0 itself was already in the previous pin. nixpkgs master still had 4.0.0 with the same flags and no open PR, and `cache.nixos.org` returned 404 for the stock output, so hydra did not supply a binary either (that last part is consistent with a hydra failure, not proof of one).

## The obvious fix does not work

`-DMUSE_COMPILE_USE_UNITY=OFF` (an `option(... ON)` at `CMakeLists.txt:163` of the release tarball, consumed at `muse/buildscripts/cmake/DeclareModuleSetup.cmake:106`) gets past the Qt error and then fails somewhere else:

```
muse/framework/extensions/internal/extensionsession.h:28:70: error: 'Manifest' does not name a type
```

Audacity's own source depends on unity-build include order. There is no config-level fix; it needs an upstream or nixpkgs patch. A no-unity attempt costs a long local compile, so repeating it hoping for a different answer is wasted time.

## What to do

Without a fix, the practical option is to leave `pkgs.audacity` out of the package set. Before adding it back, check that nixpkgs has a newer audacity or a Qt 6.12 patch, and check `cache.nixos.org` for the stock output so a 3046-step Qt app is not compiled locally.

## Reading build status correctly

A command line that ends in `| tail` reports the exit status of the `tail`, not of the build, so a failed build can read as "exit 0, passed". Write `exit=$?` into the log and read the log, never the wrapper's status.

## Related cairns

- [[python-structuredattrs-makewrapperargs]]
