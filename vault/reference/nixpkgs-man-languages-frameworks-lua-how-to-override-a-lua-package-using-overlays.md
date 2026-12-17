---
source: cairns/nixpkgs-man-languages-frameworks-lua-how-to-override-a-lua-package-using-overlays.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lua-how-to-override-a-lua-package-using-overlays

> nixpkgs manual, languages-frameworks/lua.section.md: How to override a Lua package using overlays? -- Use the following overlay template:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lua.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#how-to-override-a-lua-package-using-overlays

### How to override a Lua package using overlays? {#how-to-override-a-lua-package-using-overlays}

Use the following overlay template:

```nix
final: prev: {

  lua = prev.lua.override {
    packageOverrides = luaself: luaprev: {

      luarocks-nix = luaprev.luarocks-nix.overrideAttrs (old: {
        pname = "luarocks-nix";
        src = /home/my_luarocks/repository;
      });
    };
  };

  luaPackages = lua.pkgs;
}
```

## Related cairns

- [[nix-reference]]
