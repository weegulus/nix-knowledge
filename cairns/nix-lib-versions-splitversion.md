+++
name = "nix-lib-versions-splitversion"
description = "lib.versions.splitVersion -- Break a version string into its component parts."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-splitversion", "builtins-splitversion", "lib-splitversion"]
related = ["nix-reference", "nix-builtin-splitversion"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.splitVersion

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/versions.nix:28` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.splitVersion`, `lib.splitVersion`

noogle: https://noogle.dev/f/lib/versions/splitVersion/

Break a version string into its component parts.

# Type

```
splitVersion :: String -> [String]
```

# Examples
:::{.example}
## `splitVersion` usage example

```nix
splitVersion "1.2.3"
=> ["1" "2" "3"]
```

:::
