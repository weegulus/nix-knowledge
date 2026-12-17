+++
name = "nix-lib-attrsets-getfirstoutput"
description = "lib.attrsets.getFirstOutput -- Get the first of the `outputs` provided by the package, or the default."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getfirstoutput", "lib-getfirstoutput"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getFirstOutput

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1963` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getFirstOutput`

noogle: https://noogle.dev/f/lib/attrsets/getFirstOutput/

Get the first of the `outputs` provided by the package, or the default.
This function is aligned with `_overrideFirst()` from the `multiple-outputs.sh` setup hook.
Like `getOutput`, the function is idempotent.

# Inputs

`outputs`

: 1\. Function argument

`pkg`

: 2\. Function argument

# Type

```
getFirstOutput :: [String] -> Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getFirstOutput` usage example

```nix
"${getFirstOutput [ "include" "dev" ] pkgs.openssl}"
=> "/nix/store/00000000000000000000000000000000-openssl-1.0.1r-dev"
```

:::
