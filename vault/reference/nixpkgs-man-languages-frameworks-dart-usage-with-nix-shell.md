---
source: cairns/nixpkgs-man-languages-frameworks-dart-usage-with-nix-shell.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-dart-usage-with-nix-shell

> nixpkgs manual, languages-frameworks/dart.section.md: Usage with nix-shell -- Using dependencies from the Nix store As `buildDartApplication` provides dependencies instead of `pub get`, Dart needs to be explicitly told where to find them.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/dart.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-dart-applications-nix-shell

### Usage with nix-shell {#ssec-dart-applications-nix-shell}

#### Using dependencies from the Nix store {#ssec-dart-applications-nix-shell-deps}

As `buildDartApplication` provides dependencies instead of `pub get`, Dart needs to be explicitly told where to find them.

Run the following commands in the source directory to configure Dart appropriately.
Do not use `pub` after doing so; it will download the dependencies itself and overwrite these changes.

```bash
cp --no-preserve=all "$pubspecLockFilePath" pubspec.lock
mkdir -p .dart_tool && cp --no-preserve=all "$packageConfig" .dart_tool/package_config.json
```

## Related cairns

- [[nix-reference]]
