+++
name = "nix-lib-attrsets-foldattrs"
description = "lib.attrsets.foldAttrs -- Apply fold functions to values grouped by key."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-foldattrs", "lib-foldattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.foldAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:820` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.foldAttrs`

noogle: https://noogle.dev/f/lib/attrsets/foldAttrs/

Apply fold functions to values grouped by key.

# Inputs

`op`

: A function, given a value and a collector combines the two.

`nul`

: The starting value.

`list_of_attrs`

: A list of attribute sets to fold together by key.

# Type

```
foldAttrs :: (a -> b -> b) -> b -> [{ [String] :: a }] -> { [String] :: b }
```

# Examples
:::{.example}
## `lib.attrsets.foldAttrs` usage example

```nix
foldAttrs (item: acc: [item] ++ acc) [] [{ a = 2; } { a = 3; }]
=> { a = [ 2 3 ]; }
```

:::
