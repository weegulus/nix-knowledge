---
source: cairns/nixpkgs-man-languages-frameworks-neovim-plugin-license-overrides.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-neovim-plugin-license-overrides

> nixpkgs manual, languages-frameworks/neovim.section.md: Plugin license overrides -- Generated Vim and Neovim plugins get their `meta.license` from GitHub license metadata when possible.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/neovim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#neovim-plugin-license-overrides

### Plugin license overrides {#neovim-plugin-license-overrides}

Generated Vim and Neovim plugins get their `meta.license` from GitHub license metadata when possible.
Some upstream repositories do not expose a license file that GitHub can detect, or only mention the license in a README.
In those cases, add a manual `meta.license` override in [overrides.nix](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/editors/vim/plugins/overrides.nix).

For example, if upstream documents that a plugin uses the Vim license but GitHub does not detect it:

```nix
{
  foo-nvim = super.foo-nvim.overrideAttrs (old: {
    meta = old.meta // {
      # README says this plugin is distributed under the Vim license.
      license = lib.licenses.vim;
    };
  });
}
```

## Related cairns

- [[nix-reference]]
