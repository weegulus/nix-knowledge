---
source: cairns/nix-lib-strings-cmakebool.md
tags: [nix-ref-generated, nix-ref-lib, lib-strings-cmakebool, lib-cmakebool]
type: reference
status: active
verified: 2026-12-08
---

> lib.strings.cmakeBool -- Create a `"-D<condition>={TRUE,FALSE}"` string that can be passed to typical CMake invocations.

# lib.strings.cmakeBool

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2251` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.cmakeBool`

noogle: https://noogle.dev/f/lib/strings/cmakeBool/

Create a `"-D<condition>={TRUE,FALSE}"` string that can be passed to typical
CMake invocations.

# Inputs

`condition`
: The condition to be made true or false

`flag`
: The controlling flag of the condition

# Type

```
cmakeBool :: String -> Bool -> String
```

# Examples
:::{.example}
## `lib.strings.cmakeBool` usage example

```nix
cmakeBool "ENABLE_STATIC_LIBS" false
=> "-DENABLESTATIC_LIBS:BOOL=FALSE"
```

:::

## Related cairns

- [[nix-reference]]
