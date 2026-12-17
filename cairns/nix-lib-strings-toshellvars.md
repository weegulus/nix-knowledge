+++
name = "nix-lib-strings-toshellvars"
description = "lib.strings.toShellVars -- Translate an attribute set `vars` into corresponding shell variable declarations using `toShellVar`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-toshellvars", "lib-toshellvars"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.toShellVars

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1417` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.toShellVars`

noogle: https://noogle.dev/f/lib/strings/toShellVars/

Translate an attribute set `vars` into corresponding shell variable declarations
using `toShellVar`.

# Inputs

`vars`
: 1\. Function argument

# Type

```
toShellVars :: {
  [String] :: String | [String] | { [String] :: String };
} -> String
```

# Examples
:::{.example}
## `lib.strings.toShellVars` usage example

```nix
let
  foo = "value";
  bar = foo;
in ''
  ${toShellVars { inherit foo bar; }}
  [[ "$foo" == "$bar" ]]
''
```

:::
