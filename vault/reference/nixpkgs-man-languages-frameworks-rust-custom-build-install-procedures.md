---
source: cairns/nixpkgs-man-languages-frameworks-rust-custom-build-install-procedures.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rust-custom-build-install-procedures

> nixpkgs manual, languages-frameworks/rust.section.md: Custom `build`/`install`-procedures -- Some packages may use custom scripts for building/installing, e.g.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rust.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#custom-buildinstall-procedures

### Custom `build`/`install`-procedures {#custom-buildinstall-procedures}

Some packages may use custom scripts for building/installing, e.g. with a `Makefile`.
In these cases, it's recommended to override the `buildPhase`/`installPhase`/`checkPhase`.

Otherwise, some steps may fail because of the modified directory structure of `target/`.

## Related cairns

- [[nix-reference]]
