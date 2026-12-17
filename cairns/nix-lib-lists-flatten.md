+++
name = "nix-lib-lists-flatten"
description = "lib.lists.flatten -- Flatten the argument into a single list; that is, nested lists are spliced into the top-level lists."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-flatten", "lib-flatten"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.flatten

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:444` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.flatten`

noogle: https://noogle.dev/f/lib/lists/flatten/

Flatten the argument into a single list; that is, nested lists are
spliced into the top-level lists.

# Inputs

`x`

: 1\. Function argument

# Type

```
flatten :: [a | [a | [a | ...]]] -> [a]
```

# Examples
:::{.example}
## `lib.lists.flatten` usage example

```nix
flatten [1 [2 [3] 4] 5]
=> [1 2 3 4 5]
flatten 1
=> [1]
```

:::
