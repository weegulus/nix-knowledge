+++
name = "nix-lib-strings-makeincludepath"
description = "lib.strings.makeIncludePath -- Construct an include search path (such as C_INCLUDE_PATH) containing the header files for a set of packages or paths."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-makeincludepath", "lib-makebinpath", "lib-makeincludepath", "lib-makelibrarypath", "lib-strings-makebinpath", "lib-strings-makelibrarypath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.makeIncludePath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:711` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeBinPath`, `lib.makeIncludePath`, `lib.makeLibraryPath`, `lib.strings.makeBinPath`, `lib.strings.makeLibraryPath`

noogle: https://noogle.dev/f/lib/strings/makeIncludePath/

Construct an include search path (such as C_INCLUDE_PATH) containing the
header files for a set of packages or paths.

# Inputs

`packages`
: List of packages

# Type

```
makeIncludePath :: [Derivation] -> String
```

# Examples
:::{.example}
## `lib.strings.makeIncludePath` usage example

```nix
makeIncludePath [ "/usr" "/usr/local" ]
=> "/usr/include:/usr/local/include"
pkgs = import <nixpkgs> { }
makeIncludePath [ pkgs.openssl pkgs.zlib ]
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r-dev/include:/nix/store/wwh7mhwh269sfjkm6k5665b5kgp7jrk2-zlib-1.2.8-dev/include"
```

:::
