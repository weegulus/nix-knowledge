+++
name = "nix-lib-strings-makebinpath"
description = "lib.strings.makeBinPath -- Construct a binary search path (such as $PATH) containing the binaries for a set of packages."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-makebinpath", "lib-makebinpath", "lib-makeincludepath", "lib-makelibrarypath", "lib-strings-makeincludepath", "lib-strings-makelibrarypath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.makeBinPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:739` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeBinPath`, `lib.makeIncludePath`, `lib.makeLibraryPath`, `lib.strings.makeIncludePath`, `lib.strings.makeLibraryPath`

noogle: https://noogle.dev/f/lib/strings/makeBinPath/

Construct a binary search path (such as $PATH) containing the
binaries for a set of packages.

# Inputs

`packages`
: List of packages

# Type

```
makeBinPath :: [Derivation] -> String
```

# Examples
:::{.example}
## `lib.strings.makeBinPath` usage example

```nix
makeBinPath ["/root" "/usr" "/usr/local"]
=> "/root/bin:/usr/bin:/usr/local/bin"
```

:::
