---
source: cairns/nixpkgs-man-languages-frameworks-lisp-loading-asdf.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lisp-loading-asdf

> nixpkgs manual, languages-frameworks/lisp.section.md: Loading ASDF -- For best results, avoid calling `(require 'asdf)` when using the library-generated wrappers.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lisp.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lisp-loading-asdf

### Loading ASDF {#lisp-loading-asdf}

For best results, avoid calling `(require 'asdf)` when using the
library-generated wrappers.

Use `(load (ext:getenv "ASDF"))` instead, supplying your implementation's way of
getting an environment variable for `ext:getenv`. This will load the
(pre-compiled to FASL) Nixpkgs-provided version of ASDF.

## Related cairns

- [[nix-reference]]
