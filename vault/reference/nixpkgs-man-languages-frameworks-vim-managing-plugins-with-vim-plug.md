---
source: cairns/nixpkgs-man-languages-frameworks-vim-managing-plugins-with-vim-plug.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-vim-managing-plugins-with-vim-plug

> nixpkgs manual, languages-frameworks/vim.section.md: Managing plugins with vim-plug -- To use vim-plug to manage your Vim plugins the following example can be used:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/vim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#managing-plugins-with-vim-plug

## Managing plugins with vim-plug {#managing-plugins-with-vim-plug}

To use [vim-plug](https://github.com/junegunn/vim-plug) to manage your Vim
plugins the following example can be used:

```nix
vim-full.customize {
  vimrcConfig.packages.myVimPackage = with pkgs.vimPlugins; {
    # loaded on launch
    plug.plugins = [
      youcompleteme
      fugitive
      phpCompletion
      elm-vim
    ];
  };
}
```

Note: this is not possible anymore for Neovim.

## Related cairns

- [[nix-reference]]
