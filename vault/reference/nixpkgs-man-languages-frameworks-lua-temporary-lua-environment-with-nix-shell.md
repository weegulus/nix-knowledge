---
source: cairns/nixpkgs-man-languages-frameworks-lua-temporary-lua-environment-with-nix-shell.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-lua-temporary-lua-environment-with-nix-shell

> nixpkgs manual, languages-frameworks/lua.section.md: Temporary Lua environment with `nix-shell` -- There are two methods for loading a shell with Lua packages.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/lua.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#temporary-lua-environment-with-nix-shell

### Temporary Lua environment with `nix-shell` {#temporary-lua-environment-with-nix-shell}


There are two methods for loading a shell with Lua packages. The first and recommended method
is to create an environment with `lua.buildEnv` or `lua.withPackages` and load that. E.g.

```sh
$ nix-shell -p 'lua.withPackages(ps: with ps; [ busted luafilesystem ])'
```

opens a shell from which you can launch the interpreter

```sh
[nix-shell:~] lua
```

The other method, which is not recommended, does not create an environment and requires you to list the packages directly,

```sh
$ nix-shell -p lua.pkgs.busted lua.pkgs.luafilesystem
```
Again, it is possible to launch the interpreter from the shell.
The Lua interpreter has the attribute `pkgs` which contains all Lua libraries for that specific interpreter.

## Related cairns

- [[nix-reference]]
