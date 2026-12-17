---
source: cairns/nixpkgs-man-packages-dlib-compiling-without-avx-support.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-dlib-compiling-without-avx-support

> nixpkgs manual, packages/dlib.section.md: Compiling without AVX support -- Especially older CPUs don't support AVX (Advanced Vector Extensions) instructions that are used by DLib to optimize their algorithms.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/dlib.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#compiling-without-avx-support

## Compiling without AVX support {#compiling-without-avx-support}

Especially older CPUs don't support [AVX](https://en.wikipedia.org/wiki/Advanced_Vector_Extensions) (Advanced Vector Extensions) instructions that are used by DLib to optimize their algorithms.

On the affected hardware, errors like `Illegal instruction` will occur. In those cases, AVX support needs to be disabled:

```nix
self: super: { dlib = super.dlib.override { avxSupport = false; }; }
```

## Related cairns

- [[nix-reference]]
