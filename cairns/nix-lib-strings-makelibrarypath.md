+++
name = "nix-lib-strings-makelibrarypath"
description = "lib.strings.makeLibraryPath -- Construct a library search path (such as RPATH) containing the libraries for a set of packages Inputs `packages` : List of packages Type"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-makelibrarypath", "lib-makebinpath", "lib-makeincludepath", "lib-makelibrarypath", "lib-strings-makebinpath", "lib-strings-makeincludepath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.makeLibraryPath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:680` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeBinPath`, `lib.makeIncludePath`, `lib.makeLibraryPath`, `lib.strings.makeBinPath`, `lib.strings.makeIncludePath`

noogle: https://noogle.dev/f/lib/strings/makeLibraryPath/

Construct a library search path (such as RPATH) containing the
libraries for a set of packages

# Inputs

`packages`
: List of packages

# Type

```
makeLibraryPath :: [Derivation] -> String
```

# Examples
:::{.example}
## `lib.strings.makeLibraryPath` usage example

```nix
makeLibraryPath [ "/usr" "/usr/local" ]
=> "/usr/lib:/usr/local/lib"
pkgs = import <nixpkgs> { }
makeLibraryPath [ pkgs.openssl pkgs.zlib ]
=> "/nix/store/9rz8gxhzf8sw4kf2j2f1grr49w8zx5vj-openssl-1.0.1r/lib:/nix/store/wwh7mhwh269sfjkm6k5665b5kgp7jrk2-zlib-1.2.8/lib"
```

:::
