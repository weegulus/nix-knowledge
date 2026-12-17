---
source: cairns/nixpkgs-man-languages-frameworks-neovim-luarocks-based-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-neovim-luarocks-based-plugins

> nixpkgs manual, languages-frameworks/neovim.section.md: LuaRocks based plugins -- To automatically handle plugin dependencies, several Neovim plugins upload their package to LuaRocks.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/neovim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#neovim-luarocks-based-plugins

## LuaRocks based plugins {#neovim-luarocks-based-plugins}

To automatically handle plugin dependencies, several Neovim plugins
upload their package to [LuaRocks](https://www.luarocks.org). This means less work for nixpkgs maintainers in the long term as dependencies get updated automatically.
This means several Neovim plugins are first packaged as nixpkgs [lua
packages](#packaging-a-library-on-luarocks), and converted via `buildNeovimPlugin` in
a vim plugin. This conversion is necessary because Neovim expects lua folders to be
top-level while LuaRocks installs them in various subfolders by default.

For instance:
```nix
{
  rtp-nvim = neovimUtils.buildNeovimPlugin { luaAttr = luaPackages.rtp-nvim; };
}
```
To update these packages, you should use the lua updater rather than vim's.

To add a lua package to the `vimPlugins` set, add it to the `luarocksPackageNames` list in [luaPackagePlugins.nix](https://github.com/nixos/nixpkgs/blob/master/pkgs/applications/editors/vim/plugins/luaPackagePlugins.nix).

## Related cairns

- [[nix-reference]]
