---
source: cairns/nixpkgs-man-build-helpers-dev-shell-tools-unstructuredderivationinputenv-usage-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-dev-shell-tools-unstructuredderivationinputenv-usage-example

> nixpkgs manual, build-helpers/dev-shell-tools.chapter.md: `unstructuredDerivationInputEnv` usage example --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/dev-shell-tools.chapter.md`

## `unstructuredDerivationInputEnv` usage example

```nix
devShellTools.unstructuredDerivationInputEnv {
  drvAttrs = {
    name = "foo";
    buildInputs = [
      hello
      figlet
    ];
    builder = bash;
    args = [
      "-c"
      "${./builder.sh}"
    ];
  };
}
# => {
#  name = "foo";
#  buildInputs = "/nix/store/...-hello /nix/store/...-figlet";
#  builder = "/nix/store/...-bash";
#}
```

Note that `args` is not included, because Nix does not add it to the builder process environment.

:::

## Related cairns

- [[nix-reference]]
