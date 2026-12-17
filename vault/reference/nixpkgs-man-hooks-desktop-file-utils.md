---
source: cairns/nixpkgs-man-hooks-desktop-file-utils.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-desktop-file-utils

> nixpkgs manual, hooks/desktop-file-utils.section.md: desktop-file-utils -- This setup hook removes the MIME cache (located at `$out/share/applications/mimeinfo.cache`) in the `preFixupPhase`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/desktop-file-utils.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#desktop-file-utils

# desktop-file-utils {#desktop-file-utils}

This setup hook removes the MIME cache (located at `$out/share/applications/mimeinfo.cache`) in the `preFixupPhase`.

This hook is necessary because `mimeinfo.cache` can be created when a package uses `desktop-file-utils`, resulting in collisions if multiple packages are installed that contain this file (as in [#48295](https://github.com/NixOS/nixpkgs/issues/48295)).

## Related cairns

- [[nix-reference]]
