+++
name = "nix-lib-meta-getexe"
description = "lib.meta.getExe -- Get the path to the main program of a package based on `meta.mainProgram` Inputs `x` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-getexe", "lib-getexe"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.getExe

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:525` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getExe`

noogle: https://noogle.dev/f/lib/meta/getExe/

Get the path to the main program of a package based on `meta.mainProgram`

# Inputs

`x`

: 1\. Function argument

# Type

```
getExe :: Derivation -> StorePath
```

# Examples
:::{.example}
## `lib.meta.getExe` usage example

```nix
getExe pkgs.hello
=> "/nix/store/g124820p9hlv4lj8qplzxw1c44dxaw1k-hello-2.12/bin/hello"
getExe pkgs.mustache-go
=> "/nix/store/am9ml4f4ywvivxnkiaqwr0hyxka1xjsf-mustache-go-1.3.0/bin/mustache"
```

:::
