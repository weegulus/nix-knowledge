---
source: cairns/nixpkgs-man-languages-frameworks-lisp-loading-systems.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lisp-loading-systems

> nixpkgs manual, languages-frameworks/lisp.section.md: Loading systems -- There, you can use `asdf:load-system`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lisp.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lisp-loading-systems

### Loading systems {#lisp-loading-systems}

There, you can use `asdf:load-system`. This works by setting the right
values for the `CL_SOURCE_REGISTRY`/`ASDF_OUTPUT_TRANSLATIONS` environment
variables, so that systems are found in the Nix store and pre-compiled FASLs are
loaded.

## Related cairns

- [[nix-reference]]
