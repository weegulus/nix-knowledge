+++
name = "nix-lib-attrsets-getstatic"
description = "lib.attrsets.getStatic -- Get a package's `static` output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getstatic", "lib-getstatic"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getStatic

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2055` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getStatic`

noogle: https://noogle.dev/f/lib/attrsets/getStatic/

Get a package's `static` output.
If the output does not exist, fallback to `.lib`, then to `.out`, and then to the default.

# Inputs

`pkg`

: The package whose `static` output will be retrieved.

# Type

```
getStatic :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getStatic` usage example

```nix
"${lib.getStatic pkgs.glibc}"
=> "/nix/store/00000000000000000000000000000000-glibc-2.39-52-static"
```

:::
