---
source: cairns/nixpkgs-man-languages-frameworks-agda-compiling-agda.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-agda-compiling-agda

> nixpkgs manual, languages-frameworks/agda.section.md: Compiling Agda -- Agda modules can be compiled using the GHC backend with the `--compile` flag.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/agda.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#compiling-agda

## Compiling Agda {#compiling-agda}

Agda modules can be compiled using the GHC backend with the `--compile` flag. A version of `ghc` with `ieee754` is made available to the Agda program via the `--with-compiler` flag.
This can be overridden by a different version of `ghc` as follows:

```nix
agda.withPackages {
  pkgs = [
    # ...
  ];
  ghc = haskell.compiler.ghcHEAD;
}
```

To install Agda without GHC, use `ghc = null;`.

## Related cairns

- [[nix-reference]]
