---
source: cairns/nixpkgs-man-languages-frameworks-typst-custom-environment.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-typst-custom-environment

> nixpkgs manual, languages-frameworks/typst.section.md: Custom Environment -- You can create a custom Typst environment with a selected set of packages from Typst Universe using the following code.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/typst.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#typst-custom-environment

## Custom Environment {#typst-custom-environment}

You can create a custom Typst environment with a selected set of packages from **Typst Universe** using the following code. It is also possible to specify a Typst package with a specific version (e.g., `cetz_0_3_0`). A package without a version number will always refer to its latest version.

```nix
typst.withPackages (
  p: with p; [
    polylux_0_4_0
    cetz_0_3_0
  ]
)
```

For more customisation options, you can invoke the wrapper directly:

```nix
typst.wrapper {
  packages = p: [ ];
  fonts = [ ];
  extraWrapperArgs = [ ];
}
```

## Related cairns

- [[nix-reference]]
