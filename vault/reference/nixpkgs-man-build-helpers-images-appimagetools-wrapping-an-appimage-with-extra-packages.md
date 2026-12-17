---
source: cairns/nixpkgs-man-build-helpers-images-appimagetools-wrapping-an-appimage-with-extra-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-appimagetools-wrapping-an-appimage-with-extra-packages

> nixpkgs manual, build-helpers/images/appimagetools.section.md: Wrapping an AppImage with extra packages --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/appimagetools.section.md`

# Wrapping an AppImage with extra packages

```nix
{ appimageTools, fetchurl }:
appimageTools.wrapType2 {
  pname = "irccloud";
  version = "0.16.0";

  src = fetchurl {
    url = "https://github.com/irccloud/irccloud-desktop/releases/download/v${version}/IRCCloud-${version}-linux-x86_64.AppImage";
    hash = "sha256-/hMPvYdnVB1XjKgU2v47HnVvW4+uC3rhRjbucqin4iI=";
  };

  extraPkgs = pkgs: [ pkgs.at-spi2-core ];
}
```

:::

## Related cairns

- [[nix-reference]]
