---
source: cairns/nixpkgs-man-languages-frameworks-cosmic-icons.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-cosmic-icons

> nixpkgs manual, languages-frameworks/cosmic.section.md: Icons -- COSMIC applications can use icons from the COSMIC icon theme.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/cosmic.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-cosmic-icons

### Icons {#ssec-cosmic-icons}

COSMIC applications can use icons from the COSMIC icon theme. While COSMIC applications can build
and run without these icons, they would be missing visual elements. The `libcosmicAppHook`
automatically includes `cosmic-icons` in the wrapped application's `XDG_DATA_DIRS` as a fallback,
ensuring that the application has access to its required icons even if the system doesn't have the
COSMIC icon theme installed globally.

Unlike the `cosmic-settings` fallback, the `cosmic-icons` fallback cannot be removed or disabled, as
it is essential for COSMIC applications to have access to these icons for proper visual rendering.

## Related cairns

- [[nix-reference]]
