+++
name = "nixpkgs-man-languages-frameworks-vim-managing-plugins-with-vim-plug"
description = "nixpkgs manual, languages-frameworks/vim.section.md: Managing plugins with vim-plug -- To use vim-plug to manage your Vim plugins the following example can be used:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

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
