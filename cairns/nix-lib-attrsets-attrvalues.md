+++
name = "nix-lib-attrsets-attrvalues"
description = "lib.attrsets.attrValues -- Returns the values of all attributes in the given set, sorted by attribute name."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-attrvalues", "builtins-attrvalues", "lib-attrvalues"]
related = ["nix-reference", "nix-builtin-attrvalues"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.attrValues

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:558` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `builtins.attrValues`, `lib.attrValues`

noogle: https://noogle.dev/f/lib/attrsets/attrValues/

Returns the values of all attributes in the given set, sorted by
attribute name.

# Type

```
attrValues :: { [String] :: a } -> [a]
```

# Examples
:::{.example}
## `lib.attrsets.attrValues` usage example

```nix
attrValues {c = 3; a = 1; b = 2;}
=> [1 2 3]
```

:::
