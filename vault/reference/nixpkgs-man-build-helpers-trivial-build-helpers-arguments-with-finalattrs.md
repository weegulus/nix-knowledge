---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-arguments-with-finalattrs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-arguments-with-finalattrs

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Arguments with finalAttrs -- In parameters that reference this section, you may either pass the value itself, or a function that produces it.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-finalAttrs

## Arguments with finalAttrs {#trivial-builder-finalAttrs}

In parameters that reference this section, you may either pass the value itself,
or a function that produces it.
When it's a function the argument value is [`finalAttrs`] from [`mkDerivation`].

Typically both the *attributes* and *script* arguments support this, simultaneously if needed.

::: {.example #ex-trivial-builder-finalAttrs}

## Related cairns

- [[nix-reference]]
