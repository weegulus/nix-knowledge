---
source: cairns/nixpkgs-man-languages-frameworks-lua-lua-contributing-guidelines.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lua-lua-contributing-guidelines

> nixpkgs manual, languages-frameworks/lua.section.md: Lua Contributing guidelines -- Following rules should be respected: * Commit names of Lua libraries should reflect that they are Lua libraries, so write for example `luaPackages.luafilesys...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lua.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lua-contributing

### Lua Contributing guidelines {#lua-contributing}

Following rules should be respected:

* Commit names of Lua libraries should reflect that they are Lua libraries, so write for example `luaPackages.luafilesystem: 1.11 -> 1.12`.
* Packages in Nixpkgs must not depend on the `lua`, `lua5` or `luaPackages` aliases. Depend on an explicit version instead, e.g. `lua5_4` or `lua54Packages`.

## Related cairns

- [[nix-reference]]
