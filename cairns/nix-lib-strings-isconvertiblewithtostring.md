+++
name = "nix-lib-strings-isconvertiblewithtostring"
description = "lib.strings.isConvertibleWithToString -- Check whether a list or other value `x` can be passed to `toString`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-isconvertiblewithtostring"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isConvertibleWithToString

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2674` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/isConvertibleWithToString/

Check whether a list or other value `x` can be passed to `toString`.

Many types of value are coercible to string this way, including `int`, `float`,
`null`, `bool`, `list` of similarly coercible values.

# Inputs

`val`
: 1\. Function argument

# Type

```
isConvertibleWithToString :: Any -> Bool
```
