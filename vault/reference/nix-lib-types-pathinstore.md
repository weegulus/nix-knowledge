---
source: cairns/nix-lib-types-pathinstore.md
tags: [nix-ref-generated, nix-ref-lib, lib-types-pathinstore]
type: reference
status: active
verified: 2026-12-08
---

> lib.types.pathInStore -- A path that is contained in the Nix store.

# lib.types.pathInStore

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:923` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

A path that is contained in the Nix store. This can be a top-level store
path like `pkgs.hello` or a descendant like `"${pkgs.hello}/bin/hello"`,
(or, more simply, `lib.getExe pkgs.hello`).

## Related cairns

- [[nix-reference]]
