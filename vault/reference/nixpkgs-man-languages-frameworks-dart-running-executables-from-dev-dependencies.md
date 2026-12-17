---
source: cairns/nixpkgs-man-languages-frameworks-dart-running-executables-from-dev-dependencies.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-dart-running-executables-from-dev-dependencies

> nixpkgs manual, languages-frameworks/dart.section.md: Running executables from dev_dependencies -- Many Dart applications require executables from the `dev_dependencies` section in `pubspec.yaml` to be run before building them.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/dart.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-dart-applications-build-tools

### Running executables from dev_dependencies {#ssec-dart-applications-build-tools}

Many Dart applications require executables from the `dev_dependencies` section in `pubspec.yaml` to be run before building them.

This can be done in `preBuild`, in one of two ways:

1. Packaging the tool with `buildDartApplication`, adding it to Nixpkgs, and running it like any other application
2. Running the tool from the package cache

Of these methods, the first is recommended when using a tool that does not need
to be of a specific version.

For the second method, the `packageRun` function from the `dartConfigHook` can be used.
This is an alternative to `dart run` that does not rely on Pub.

e.g., for `build_runner`:

```bash
packageRun build_runner build
```

Do _not_ use `dart run <package_name>`, as this will attempt to download dependencies with Pub.

## Related cairns

- [[nix-reference]]
