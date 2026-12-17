---
source: cairns/nixpkgs-man-languages-frameworks-gnome-i-need-to-wrap-a-binary-outside-bin-and-libexec-di-05a315.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-gnome-i-need-to-wrap-a-binary-outside-bin-and-libexec-di-05a315

> nixpkgs manual, languages-frameworks/gnome.section.md: I need to wrap a binary outside `bin` and `libexec` directories. -- You can manually trigger the wrapping with `wrapGApp` in `preFixup` phase.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/gnome.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-gnome-common-issues-weird-location

### I need to wrap a binary outside `bin` and `libexec` directories. {#ssec-gnome-common-issues-weird-location}

You can manually trigger the wrapping with `wrapGApp` in `preFixup` phase. It takes a path to a program as a first argument; the remaining arguments are passed directly to [`wrapProgram`](#fun-wrapProgram) function.

## Related cairns

- [[nix-reference]]
