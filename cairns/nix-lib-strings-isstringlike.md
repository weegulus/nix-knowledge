+++
name = "nix-lib-strings-isstringlike"
description = "lib.strings.isStringLike -- Check whether a value can be coerced to a string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-isstringlike", "lib-isstringlike"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isStringLike

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2703` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.isStringLike`

noogle: https://noogle.dev/f/lib/strings/isStringLike/

Check whether a value can be coerced to a string.
The value must be a string, path, or attribute set.

String-like values can be used without explicit conversion in
string interpolations and in most functions that expect a string.

# Inputs

`x`
: 1\. Function argument

# Type

```
isStringLike :: Any -> Bool
```
