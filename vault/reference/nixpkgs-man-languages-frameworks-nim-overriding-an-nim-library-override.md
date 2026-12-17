---
source: cairns/nixpkgs-man-languages-frameworks-nim-overriding-an-nim-library-override.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-nim-overriding-an-nim-library-override

> nixpkgs manual, languages-frameworks/nim.section.md: Overriding an Nim library override -- The `nimOverrides` attrset makes it possible to modify overrides in a few different ways.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/nim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#nim-lock-overrides-overrides

### Overriding an Nim library override {#nim-lock-overrides-overrides}

The `nimOverrides` attrset makes it possible to modify overrides in a few different ways.

Override a package internal to its definition:
```nix
{
  lib,
  buildNimPackage,
  nimOverrides,
  libressl,
}:

let
  buildNimPackage' = buildNimPackage.override {
    nimOverrides = nimOverrides.override { openssl = libressl; };
  };
in
buildNimPackage' (finalAttrs: {
  pname = "foo";
  # …
})
```

Override a package externally:
```nix
{ pkgs }:
{
  foo = pkgs.foo.override {
    buildNimPackage = pkgs.buildNimPackage.override {
      nimOverrides = pkgs.nimOverrides.override { openssl = libressl; };
    };
  };
}
```

## Related cairns

- [[nix-reference]]
