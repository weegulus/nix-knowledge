---
source: cairns/nixpkgs-man-build-helpers-special-mkprotonbinderivation-update-script.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkprotonbinderivation-update-script

> nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: Update script -- `pkgs.proton-bin-update-script` creates a `passthru.updateScript` for packages built with `mkProtonBinDerivation`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkprotonbinderivation.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkProtonBinDerivation-update-script

## Update script {#sec-pkgs-mkProtonBinDerivation-update-script}

`pkgs.proton-bin-update-script` creates a `passthru.updateScript` for packages built with `mkProtonBinDerivation`.
It takes an attribute set with a single attribute:

`latestVersionCommand` (String)

: A shell snippet printing the latest upstream version.
  `curl` and `jq` are available to it.

The script updates `version` and the `src` of every system in `meta.platforms`, currently supporting `x86_64-linux` and `aarch64-linux`.
Each system's release is fetched on the local machine. It exits without changes when the package is already at the latest version.

The script reads the package to update from the environment set by `maintainers/scripts/update.nix`, so it has to be run through it:

```shell
nix-shell maintainers/scripts/update.nix --argstr package proton-ge-bin
```

## Related cairns

- [[nix-reference]]
