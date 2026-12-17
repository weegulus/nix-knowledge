+++
name = "nix-lib-lists-imap1"
description = "lib.lists.imap1 -- Map with index starting from 1 Inputs `f` : 1\\."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-imap1", "lib-imap", "lib-imap1", "lib-misc-imap"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.imap1

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:346` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.imap`, `lib.imap1`, `lib.misc.imap`

noogle: https://noogle.dev/f/lib/lists/imap1/

Map with index starting from 1

# Inputs

`f`

: 1\. Function argument

`list`

: 2\. Function argument

# Type

```
imap1 :: (Int -> a -> b) -> [a] -> [b]
```

# Examples
:::{.example}
## `lib.lists.imap1` usage example

```nix
imap1 (i: v: "${v}-${toString i}") ["a" "b"]
=> [ "a-1" "b-2" ]
```

:::
