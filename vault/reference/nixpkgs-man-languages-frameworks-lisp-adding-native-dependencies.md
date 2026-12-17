---
source: cairns/nixpkgs-man-languages-frameworks-lisp-adding-native-dependencies.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lisp-adding-native-dependencies

> nixpkgs manual, languages-frameworks/lisp.section.md: Adding native dependencies -- The Quicklisp files contain ASDF dependency data, but don't include native library (CFFI) dependencies, and, in the case of ABCL, Java dependencies.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lisp.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lisp-quicklisp-adding-native-dependencies

### Adding native dependencies {#lisp-quicklisp-adding-native-dependencies}

The Quicklisp files contain ASDF dependency data, but don't include native
library (CFFI) dependencies, and, in the case of ABCL, Java dependencies.

The `ql.nix` file contains a long list of overrides, where these dependencies
can be added.

Packages defined in `packages.nix` contain these dependencies naturally.

## Related cairns

- [[nix-reference]]
