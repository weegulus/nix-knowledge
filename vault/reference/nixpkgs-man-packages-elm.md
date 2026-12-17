---
source: cairns/nixpkgs-man-packages-elm.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-elm

> nixpkgs manual, packages/elm.section.md: Elm -- To start a development environment, run:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/elm.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-elm

# Elm {#sec-elm}

To start a development environment, run:

```ShellSession
nix-shell -p elmPackages.elm elmPackages.elm-format
```

To update the Elm compiler, see `nixpkgs/pkgs/development/compilers/elm/README.md`.

To package Elm applications, [read about elm2nix](https://github.com/hercules-ci/elm2nix#elm2nix).

## Related cairns

- [[nix-reference]]
