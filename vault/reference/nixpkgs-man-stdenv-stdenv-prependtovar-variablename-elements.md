---
source: cairns/nixpkgs-man-stdenv-stdenv-prependtovar-variablename-elements.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-prependtovar-variablename-elements

> nixpkgs manual, stdenv/stdenv.chapter.md: `prependToVar` \<variableName\> \<elements...\> -- Prepend elements to a variable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fun-prependToVar

### `prependToVar` \<variableName\> \<elements...\> {#fun-prependToVar}

Prepend elements to a variable.

Example:

```shellSession
$ configureFlags="--disable-static"
$ prependToVar configureFlags --disable-dependency-tracking --enable-foo
$ echo $configureFlags
--disable-dependency-tracking --enable-foo --disable-static
```

## Related cairns

- [[nix-reference]]
