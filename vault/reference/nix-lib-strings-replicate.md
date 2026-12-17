---
source: cairns/nix-lib-strings-replicate.md
tags: [nix-ref-generated, nix-ref-lib, lib-strings-replicate]
type: reference
status: active
verified: 2026-12-08
---

> lib.strings.replicate -- Repeat a string `n` times, and concatenate the parts into a new string.

# lib.strings.replicate

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:452` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/replicate/

Repeat a string `n` times,
and concatenate the parts into a new string.

# Inputs

`n`
: 1\. Function argument

`s`
: 2\. Function argument

# Type

```
replicate :: Int -> String -> String
```

# Examples
:::{.example}
## `lib.strings.replicate` usage example

```nix
replicate 3 "v"
=> "vvv"
replicate 5 "hello"
=> "hellohellohellohellohello"
```

:::

## Related cairns

- [[nix-reference]]
