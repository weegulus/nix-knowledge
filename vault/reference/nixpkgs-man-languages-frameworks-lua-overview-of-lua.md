---
source: cairns/nixpkgs-man-languages-frameworks-lua-overview-of-lua.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lua-overview-of-lua

> nixpkgs manual, languages-frameworks/lua.section.md: Overview of Lua -- Several versions of the Lua interpreter are available: luajit, lua 5.1, 5.2, 5.3.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lua.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#lua-overview

### Overview of Lua {#lua-overview}

Several versions of the Lua interpreter are available: luajit, lua 5.1, 5.2, 5.3.
Each interpreter is specified with a versioned identifier, e.g. `lua5_2` refers
to Lua 5.2.
Lua libraries are in separate sets, with one set per interpreter version.

The interpreters have several common attributes. One of these attributes is
`pkgs`, which is a package set of Lua libraries for this specific
interpreter. E.g., the `busted` package corresponding to Lua 5.2 is
is `lua5_2.pkgs.busted`, and the Lua 5.5 version is `lua5_5.pkgs.busted`.
The main package set contains attributes for these package sets, e.g.
`lua52Packages` refers to `lua5_2.pkgs` and `lua55Packages` to
`lua5_5.pkgs`.

`lua`, `lua5` and `luaPackages` are convenience aliases for use outside of
nixpkgs and are currently assigned to `lua5_5` and `lua55Packages`.

Note that nixpkgs patches the non-luajit interpreters to avoid referring to
`/usr` and have `;;` (a [placeholder](https://www.lua.org/manual/5.1/manual.html#pdf-package.path) replaced with the default LUA_PATH) work correctly.

## Related cairns

- [[nix-reference]]
