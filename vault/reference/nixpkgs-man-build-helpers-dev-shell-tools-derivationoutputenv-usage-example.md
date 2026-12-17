---
source: cairns/nixpkgs-man-build-helpers-dev-shell-tools-derivationoutputenv-usage-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-dev-shell-tools-derivationoutputenv-usage-example

> nixpkgs manual, build-helpers/dev-shell-tools.chapter.md: `derivationOutputEnv` usage example --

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

## Related cairns

- [[nix-reference]]
