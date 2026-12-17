+++
name = "nix-lib-options-getfiles"
description = "lib.options.getFiles -- Extracts values of all `file` keys of the given list Type"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-getfiles", "lib-getfiles"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.getFiles

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:565` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getFiles`

noogle: https://noogle.dev/f/lib/options/getFiles/

Extracts values of all `file` keys of the given list

# Type

```
getFiles :: [{ file :: a; ... }] -> [a]
```

# Examples
:::{.example}
## `getFiles` usage example

```nix
getFiles [ { file = "file1"; } { file = "file2"; } ] // => [ "file1" "file2" ]
getFiles [ ]                                         // => [ ]
```

:::
