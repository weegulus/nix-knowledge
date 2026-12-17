+++
name = "nix-lib-meta-updatename"
description = "lib.meta.updateName -- Like `setName`, but takes the previous name as an argument."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-updatename", "lib-updatename"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.updateName

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:136` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.updateName`

noogle: https://noogle.dev/f/lib/meta/updateName/

Like `setName`, but takes the previous name as an argument.

# Inputs

`updater`

: 1\. Function argument

`drv`

: 2\. Function argument

# Type

```
updateName :: (String -> String) -> Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.meta.updateName` usage example

```nix
updateName (oldName: oldName + "-experimental") somePkg
```

:::
