+++
name = "nix-lib-lists-imap0"
description = "lib.lists.imap0 -- Map with index starting from 0 Inputs `f` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-imap0", "lib-imap0"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.imap0

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:314` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.imap0`

noogle: https://noogle.dev/f/lib/lists/imap0/

Map with index starting from 0

# Inputs

`f`

: 1\. Function argument

`list`

: 2\. Function argument

# Type

```
imap0 :: (Int -> a -> b) -> [a] -> [b]
```

# Examples
:::{.example}
## `lib.lists.imap0` usage example

```nix
imap0 (i: v: "${v}-${toString i}") ["a" "b"]
=> [ "a-0" "b-1" ]
```

:::
