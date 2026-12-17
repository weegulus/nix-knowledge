+++
name = "nixpkgs-man-build-helpers-dev-shell-tools-derivationoutputenv-usage-example"
description = "nixpkgs manual, build-helpers/dev-shell-tools.chapter.md: `derivationOutputEnv` usage example --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/dev-shell-tools.chapter.md`

## `derivationOutputEnv` usage example

```nix
let
  pkg = hello;
in
devShellTools.derivationOutputEnv {
  outputList = pkg.outputs;
  outputMap = pkg;
}
```

:::
