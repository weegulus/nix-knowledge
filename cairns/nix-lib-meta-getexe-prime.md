+++
name = "nix-lib-meta-getexe-prime"
description = "lib.meta.getExe' -- Get the path of a program of a derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-getexe-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.getExe'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:571` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/meta/getExe'/

Get the path of a program of a derivation.

# Inputs

`x`

: 1\. Function argument

`y`

: 2\. Function argument

# Type

```
getExe' :: Derivation -> String -> StorePath
```

# Examples
:::{.example}
## `lib.meta.getExe'` usage example

```nix
getExe' pkgs.hello "hello"
=> "/nix/store/g124820p9hlv4lj8qplzxw1c44dxaw1k-hello-2.12/bin/hello"
getExe' pkgs.imagemagick "convert"
=> "/nix/store/5rs48jamq7k6sal98ymj9l4k2bnwq515-imagemagick-7.1.1-15/bin/convert"
```

:::
