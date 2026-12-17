---
source: cairns/nixpkgs-man-stdenv-passthru.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-passthru

> nixpkgs manual, stdenv/passthru.chapter.md: Passthru-attributes -- [] [] <!-- legacy anchors --> As opposed to most other `mkDerivation` input attributes, `passthru` is not passed to the derivation's `builder` executable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/passthru.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#chap-passthru

# Passthru-attributes {#chap-passthru}
[]{#var-stdenv-passthru} []{#special-variables} <!-- legacy anchors -->

As opposed to most other `mkDerivation` input attributes, `passthru` is not passed to the derivation's [`builder` executable](https://nixos.org/manual/nix/stable/expressions/derivations.html#attr-builder).
Changing it will not trigger a rebuild – it is "passed through".
Its value can be accessed as if it was set inside a derivation.

::: {.note}
`passthru` attributes follow no particular schema, but there are a few [conventional patterns](#sec-common-passthru-attributes).
:::

:::{.example #ex-accessing-passthru}

## Related cairns

- [[nix-reference]]
