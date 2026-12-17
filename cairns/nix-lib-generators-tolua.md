+++
name = "nix-lib-generators-tolua"
description = "lib.generators.toLua -- Translate a simple Nix expression to Lua representation with occasional Lua-inlines that can be constructed by `mkLuaInline` function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-generators-tolua"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.generators.toLua

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/generators.nix:839` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/generators/toLua/

Translate a simple Nix expression to Lua representation with occasional
Lua-inlines that can be constructed by `mkLuaInline` function.

Configuration:

* `multiline` - by default is true which results in indented block-like view.
* `indent` - initial indent.
* `asBindings` - by default generate single value, but with this use attrset to set global vars.

::: {.note}
Regardless of multiline parameter there is no trailing newline.
:::

# Inputs

Structured function argument

: multiline (optional, default: `true`)
  : If this option is true, the output is indented with newlines for attribute sets and lists
: indent (optional, default: `""`)
  : Initial indentation level
: asBindings (optional, default: `false`)
  : Interpret as variable bindings

Value

: The value to be converted to Lua

# Type

```
toLua :: { multiline :: Bool; indent :: String; asBindings :: Bool; } -> Any -> String
```

# Examples
:::{.example}
## `lib.generators.toLua` usage example

```nix
generators.toLua {}
  {
    cmd = [ "typescript-language-server" "--stdio" ];
    settings.workspace.library = mkLuaInline ''vim.api.nvim_get_runtime_file("", true)'';
  }
->
 {
   ["cmd"] = {
     "typescript-language-server",
     "--stdio"
   },
   ["settings"] = {
     ["workspace"] = {
       ["library"] = (vim.api.nvim_get_runtime_file("", true))
     }
   }
 }
```

:::
