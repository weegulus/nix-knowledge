---
source: cairns/nixpkgs-man-hooks-installfonts.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installfonts

> nixpkgs manual, hooks/installFonts.section.md: `installFonts` -- This hook installs common font formats to the proper location.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installFonts.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installfonts

# `installFonts` {#installfonts}

This hook installs common font formats to the proper location. In its default state, the hook automatically handles ttf, ttc, otf, bdf, and psf. Given a `webfont` output, woff and woff2 formats will be installed under this output.

The automatic behavior of the hook can be disabled by setting the `dontInstallFonts` variable to true.

Additionally, it exposes the `installFont` function that can be used from your `postInstall`
hook, to install additional formats:

## Related cairns

- [[nix-reference]]
