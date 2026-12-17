---
source: cairns/nixpkgs-man-languages-frameworks-hare-example-for-harehook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-hare-example-for-harehook

> nixpkgs manual, languages-frameworks/hare.section.md: Example for `hareHook` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/hare.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ex-hareHook

## Example for `hareHook` {#ex-hareHook}

```nix
{
  hareHook,
  lib,
  stdenv,
}:
stdenv.mkDerivation {
  pname = "<name>";
  version = "<version>";
  src = "<src>";

  nativeBuildInputs = [ hareHook ];

  meta = {
    description = "<description>";
    inherit (hareHook) badPlatforms platforms;
  };
}
```

## Related cairns

- [[nix-reference]]
