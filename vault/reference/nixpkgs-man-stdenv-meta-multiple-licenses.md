---
source: cairns/nixpkgs-man-stdenv-meta-multiple-licenses.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-meta-multiple-licenses

> nixpkgs manual, stdenv/meta.chapter.md: Multiple Licenses -- If the package is covered under multiple licenses, use license operators to produce compound licenses.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/meta.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-meta-license-multiple

### Multiple Licenses {#sec-meta-license-multiple}

If the package is covered under multiple licenses, use license operators to produce compound licenses.
These operators model the structure of SPDX license expressions, and their semantics are defined in the [SPDX specification][spdx-spec].

#### `lib.licenses.OR [ ... ]` {#lib.licenses.OR}

If the user is able to choose between two or more licenses, use `OR`.

```nix
# Apache-2.0 OR MIT
lib.licenses.OR [
  lib.licenses.asl20
  lib.licenses.mit
]
```

#### `lib.licenses.AND [ ... ]` {#lib.licenses.AND}

If the user must simultaneously abide by the rules of two or more licenses, use `AND`.

```nix
# GPL-2.0-only AND CC-BY-3.0
lib.licenses.AND [
  lib.licenses.gpl2Only
  lib.licenses.cc-by-30
]
```

#### `lib.licenses.WITH license exception` {#lib.licenses.WITH}

If the license text is modified from the original, use `WITH`.
Common license exceptions are included in `lib.licenses`.

```nix
# Apache-2.0 WITH LLVM-exception
lib.licenses.WITH lib.licenses.asl20 lib.licenses.llvm-exception
```

#### `lib.licenses.PLUS license` {#lib.licenses.PLUS}

If the content is licensed under the current version of the license or any later version, use `PLUS`.
For GPL licenses, do not use the PLUS operator.
Instead use the "-or-later" license (ex. `GPL-3.0-or-later`, `lib.licenses.gpl3Plus`).

```nix
# CDDL-1.0+
lib.licenses.PLUS lib.licenses.cddl
```

## Related cairns

- [[nix-reference]]
