---
source: cairns/nixpkgs-man-languages-frameworks-neovim-plugin-optional-configuration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-neovim-plugin-optional-configuration

> nixpkgs manual, languages-frameworks/neovim.section.md: Plugin optional configuration -- Some plugins require specific configuration to work.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/neovim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#neovim-plugin-required-snippet

### Plugin optional configuration {#neovim-plugin-required-snippet}

Some plugins require specific configuration to work. We choose not to
patch those plugins but expose the necessary configuration under
`PLUGIN.passthru.initLua` for neovim plugins. For instance, the `unicode-vim` plugin
needs the path towards a unicode database so we expose the following snippet `vim.g.Unicode_data_directory="${self.unicode-vim}/autoload/unicode"` under `vimPlugins.unicode-vim.passthru.initLua`.

## Related cairns

- [[nix-reference]]
