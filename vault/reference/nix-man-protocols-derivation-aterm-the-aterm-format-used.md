---
source: cairns/nix-man-protocols-derivation-aterm-the-aterm-format-used.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-derivation-aterm-the-aterm-format-used

> nix 2.35.6+jobserver (live) manual, protocols/derivation-aterm.md: The ATerm format used -- Derivations are serialised in one of the following formats: -

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/derivation-aterm.md`
url: https://nix.dev/manual/nix/latest/protocols/derivation-aterm.html

## The ATerm format used

Derivations are serialised in one of the following formats:

- ```
  Derive(...)
  ```

  For all stable derivations.

- ```
  DrvWithVersion(<version-string>, ...)
  ```

  The only `version-string`s that are in use today are for [experimental features](https://nix.dev/manual/nix/latest/development/experimental-features.html):

  - `"xp-dyn-drv"` for the [`dynamic-derivations`](https://nix.dev/manual/nix/latest/development/experimental-features.html#xp-feature-dynamic-derivations) experimental feature.

## Related cairns

- [[nix-reference]]
