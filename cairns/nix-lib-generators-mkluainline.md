+++
name = "nix-lib-generators-mkluainline"
description = "lib.generators.mkLuaInline -- Mark string as Lua expression to be inlined when processed by `toLua`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-mkluainline", "lib-mkluainline"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.mkLuaInline

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:910` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mkLuaInline`

noogle: https://noogle.dev/f/lib/generators/mkLuaInline/

Mark string as Lua expression to be inlined when processed by `toLua`.

# Inputs

`expr`

: 1\. Function argument

# Type

```
mkLuaInline :: String -> { _type = "lua-inline"; expr :: String; }
```
