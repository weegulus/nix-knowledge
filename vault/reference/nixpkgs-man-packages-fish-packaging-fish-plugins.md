---
source: cairns/nixpkgs-man-packages-fish-packaging-fish-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-fish-packaging-fish-plugins

> nixpkgs manual, packages/fish.section.md: Packaging Fish plugins -- While packages providing standalone executables belong to the top level, packages which have the sole purpose of extending Fish belong to the `fishPlugins` s...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/fish.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-fish-plugins-pkg

## Packaging Fish plugins {#sec-fish-plugins-pkg}

While packages providing standalone executables belong to the top level,
packages which have the sole purpose of extending Fish belong to the
`fishPlugins` scope and should be registered in
`pkgs/shells/fish/plugins/default.nix`.

The `buildFishPlugin` utility function can be used to automatically copy Fish
scripts from `$src/{completions,conf,conf.d,functions}` to the standard vendor
installation paths. It also sets up the test environment so that the optional
`checkPhase` is executed in a Fish shell with other already packaged plugins
and package-local Fish functions specified in `checkPlugins` and
`checkFunctionDirs` respectively.

See `pkgs/shells/fish/plugins/pure.nix` for an example of Fish plugin package
using `buildFishPlugin` and running unit tests with the `fishtape` test runner.

## Related cairns

- [[nix-reference]]
