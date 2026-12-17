---
source: cairns/nix-lib-strings-escapeshellargs.md
tags: [nix-ref-generated, nix-ref-lib, lib-strings-escapeshellargs, lib-escapeshellargs]
type: reference
status: active
verified: 2026-12-08
---

> lib.strings.escapeShellArgs -- Quote all arguments that have special characters to be safely passed to the Bourne shell.

# lib.strings.escapeShellArgs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1296` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.escapeShellArgs`

noogle: https://noogle.dev/f/lib/strings/escapeShellArgs/

Quote all arguments that have special characters to be safely passed to the
Bourne shell.

# Inputs

`args`
: 1\. Function argument

# Type

```
escapeShellArgs :: [String] -> String
```

# Examples
:::{.example}
## `lib.strings.escapeShellArgs` usage example

```nix
escapeShellArgs ["one" "two three" "four'five"]
=> "one 'two three' 'four'\\''five'"
```

:::

## Related cairns

- [[nix-reference]]
