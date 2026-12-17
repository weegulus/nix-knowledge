---
source: cairns/nixpkgs-man-stdenv-stdenv-appendtovar-variablename-elements.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-appendtovar-variablename-elements

> nixpkgs manual, stdenv/stdenv.chapter.md: `appendToVar` \<variableName\> \<elements...\> -- Append elements to a variable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fun-appendToVar

### `appendToVar` \<variableName\> \<elements...\> {#fun-appendToVar}

Append elements to a variable.

Example:

```shellSession
$ configureFlags="--disable-static"
$ appendToVar configureFlags --disable-dependency-tracking --enable-foo
$ echo $configureFlags
--disable-static --disable-dependency-tracking --enable-foo
```

## Related cairns

- [[nix-reference]]
