---
source: cairns/nixpkgs-man-stdenv-multiple-output-common-caveats.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-multiple-output-common-caveats

> nixpkgs manual, stdenv/multiple-output.chapter.md: Common caveats -- - Some configure scripts don’t like some of the parameters passed by default by the framework, e.g.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/multiple-output.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-multiple-outputs-caveats

### Common caveats {#sec-multiple-outputs-caveats}

- Some configure scripts don’t like some of the parameters passed by default by the framework, e.g. `--docdir=/foo/bar`. You can disable this by setting `setOutputFlags = false;`.

- The outputs of a single derivation can retain references to each other, but note that circular references are not allowed. (And each strongly-connected component would act as a single output anyway.)

- Most of split packages contain their core functionality in libraries. These libraries tend to refer to various kind of data that typically gets into `out`, e.g. locale strings, so there is often no advantage in separating the libraries into `lib`, as keeping them in `out` is easier.

- Some packages have hidden assumptions on install paths, which complicates splitting.

## Related cairns

- [[nix-reference]]
