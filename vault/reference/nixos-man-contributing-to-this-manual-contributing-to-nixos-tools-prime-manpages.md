---
source: cairns/nixos-man-contributing-to-this-manual-contributing-to-nixos-tools-prime-manpages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-contributing-to-this-manual-contributing-to-nixos-tools-prime-manpages

> NixOS manual, contributing-to-this-manual.chapter.md: Contributing to `nixos-*` tools' manpages -- The manual pages for the tools available in the installation image can be found in Nixpkgs by running (e.g for `nixos-rebuild`):

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/contributing-to-this-manual.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-contributing-nixos-tools

## Contributing to `nixos-*` tools' manpages {#sec-contributing-nixos-tools}

The manual pages for the tools available in the installation image can be found in Nixpkgs by running (e.g for `nixos-rebuild`):

```ShellSession
$ git ls | grep nixos-rebuild.8
```

Man pages are written in [`mdoc(7)` format](https://mandoc.bsd.lv/man/mdoc.7.html) and should be portable between mandoc and groff for rendering (except for minor differences, notably different spacing rules.)

For a preview, run `man --local-file path/to/file.8`.

Being written in `mdoc`, these manpages use semantic markup. This following subsections provides a guideline on where to apply which semantic elements.

## Related cairns

- [[nix-reference]]
