---
source: cairns/nixpkgs-man-languages-frameworks-vim-how-to-maintain-an-out-of-tree-overlay-of-vim-plug-73f117.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-vim-how-to-maintain-an-out-of-tree-overlay-of-vim-plug-73f117

> nixpkgs manual, languages-frameworks/vim.section.md: How to maintain an out-of-tree overlay of vim plugins? -- You can use the updater script to generate basic packages out of a custom vim plugin list:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/vim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#vim-out-of-tree-overlays

## How to maintain an out-of-tree overlay of vim plugins? {#vim-out-of-tree-overlays}

You can use the updater script to generate basic packages out of a custom vim
plugin list:

```
nix-shell -p vimPluginsUpdater --run vim-plugins-updater -i vim-plugin-names -o generated.nix --no-commit
```

with the contents of `vim-plugin-names` being for example:

```
repo,branch,alias
pwntester/octo.nvim,,
```

You can then reference the generated vim plugins via:

```nix
{
  myVimPlugins = pkgs.vimPlugins.extend ((pkgs.callPackage ./generated.nix { }));
}
```

## Related cairns

- [[nix-reference]]
