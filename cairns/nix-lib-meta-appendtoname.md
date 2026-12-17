+++
name = "nix-lib-meta-appendtoname"
description = "lib.meta.appendToName -- Append a suffix to the name of a package (before the version part)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-appendtoname", "lib-appendtoname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.appendToName

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:154` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.appendToName`

noogle: https://noogle.dev/f/lib/meta/appendToName/

Append a suffix to the name of a package (before the version
part).

# Inputs

`suffix`

: 1\. Function argument

# Type

```
appendToName :: String -> Derivation -> Derivation
```
