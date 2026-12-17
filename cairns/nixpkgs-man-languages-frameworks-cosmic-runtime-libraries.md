+++
name = "nixpkgs-man-languages-frameworks-cosmic-runtime-libraries"
description = "nixpkgs manual, languages-frameworks/cosmic.section.md: Runtime Libraries -- COSMIC applications built on libcosmic and Iced require several runtime libraries that are dlopen'd rather than linked directly."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/cosmic.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-cosmic-runtime-libraries

### Runtime Libraries {#ssec-cosmic-runtime-libraries}

COSMIC applications built on libcosmic and Iced require several runtime libraries that are dlopen'd
rather than linked directly. The `libcosmicAppHook` ensures that these libraries are correctly
linked by setting appropriate Rust linker flags. The libraries handled include:

- Graphics libraries (EGL, Vulkan)
- Input libraries (xkbcommon)
- Display server protocols (Wayland, X11)

This ensures that the applications will work correctly at runtime, even though they use dynamic
loading for these dependencies.
