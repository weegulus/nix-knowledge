---
source: cairns/nixpkgs-man-languages-frameworks-idris-passing-options-to-idris-commands.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-idris-passing-options-to-idris-commands

> nixpkgs manual, languages-frameworks/idris.section.md: Passing options to `idris` commands -- The `build-idris-package` function provides also optional input values to set additional options for the used `idris` commands.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/idris.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#passing-options-to-idris-commands

## Passing options to `idris` commands {#passing-options-to-idris-commands}

The `build-idris-package` function provides also optional input values to set additional options for the used `idris` commands.

Specifically, you can set `idrisBuildOptions`, `idrisTestOptions`, `idrisInstallOptions` and `idrisDocOptions` to provide additional options to the `idris` command respectively when building, testing, installing and generating docs for your package.

For example you could set

```nix
build-idris-package {
  idrisBuildOptions = [
    "--log"
    "1"
    "--verbose"
  ];

  # ...
}
```

to require verbose output during `idris` build phase.

## Related cairns

- [[nix-reference]]
