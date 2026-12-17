+++
name = "nix-lib-strings-addcontextfrom"
description = "lib.strings.addContextFrom -- Appends string context from string like object `src` to `target`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-addcontextfrom", "lib-addcontextfrom"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.addContextFrom

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:1755` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.addContextFrom`

noogle: https://noogle.dev/f/lib/strings/addContextFrom/

Appends string context from string like object `src` to `target`.

:::{.warning}
This is an implementation
detail of Nix and should be used carefully.
:::

Strings in Nix carry an invisible `context` which is a list of strings
representing store paths. If the string is later used in a derivation
attribute, the derivation will properly populate the inputDrvs and
inputSrcs.

# Inputs

`src`
: The string to take the context from. If the argument is not a string,
  it will be implicitly converted to a string.

`target`
: The string to append the context to. If the argument is not a string,
  it will be implicitly converted to a string.

# Type

```
addContextFrom :: String -> String -> String
```

# Examples
:::{.example}
## `lib.strings.addContextFrom` usage example

```nix
pkgs = import <nixpkgs> { };
addContextFrom pkgs.coreutils "bar"
=> "bar"
```

The context can be displayed using the `toString` function:

```nix
nix-repl> builtins.getContext (lib.strings.addContextFrom pkgs.coreutils "bar")
{
  "/nix/store/m1s1d2dk2dqqlw3j90jl3cjy2cykbdxz-coreutils-9.5.drv" = { ... };
}
```

:::
