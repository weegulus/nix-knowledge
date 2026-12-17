+++
name = "nixpkgs-man-hooks-desktop-to-darwin-bundle-using-desktoptodarwinbundle"
description = "nixpkgs manual, hooks/desktop-to-darwin-bundle.md: Using `desktopToDarwinBundle` --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/desktop-to-darwin-bundle.md`

### Using `desktopToDarwinBundle`

```nix
{
  stdenv,
  emptyDirectory,
  copyDesktopItems,
  desktopToDarwinBundle,
  sqlite,
}:
stdenv.mkDerivation (finalAttrs: {
  pname = "some-cross-platform-project";
  version = "1.0";

  src = emptyDirectory;

  nativeBuildInputs = [
    # Registers hook for copying freedesktop icons
    copyDesktopItems
    # Register this hook converting freedesktop files to Darwin bundles
    desktopToDarwinBundle
  ];

  buildInputs = [
    sqlite
  ];

  buildFlags = [
    "production"
  ];

  desktopItems = [
    # Copy the included desktop file from the source
    "assets/crossPlat.desktop"
  ];

  postInstall = ''
    install -Dm444 assets/crossPlat.svg "$out/share/icons/hicolor/scalable/apps/crossPlat.svg"
  '';

  meta = {
    mainProgram = "crossPlat";
    description = "runs on Darwin and Linux";
  };
})
```
:::
