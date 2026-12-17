---
source: cairns/nixpkgs-man-hooks-libiconv.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-libiconv

> nixpkgs manual, hooks/libiconv.section.md: libiconv, libintl -- A few libraries automatically add to `NIX_LDFLAGS` their library, making their symbols automatically available to the linker.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/libiconv.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#libiconv-libintl

# libiconv, libintl {#libiconv-libintl}

A few libraries automatically add to `NIX_LDFLAGS` their library, making their symbols automatically available to the linker. This includes libiconv and libintl (gettext). This is done to provide compatibility between GNU Linux, where libiconv and libintl are bundled in, and other systems where that might not be the case. Sometimes, this behavior is not desired. To disable this behavior, set `dontAddExtraLibs`.

## Related cairns

- [[nix-reference]]
