---
source: cairns/nix-lib-trivial-compare.md
tags: [nix-ref-generated, nix-ref-lib, lib-trivial-compare, lib-compare]
type: reference
status: active
verified: 2026-12-08
---

> lib.trivial.compare -- C-style comparisons a < b, compare a b => -1 a == b, compare a b => 0 a > b, compare a b => 1 Inputs `a` : 1\.

# lib.trivial.compare

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:677` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.compare`

noogle: https://noogle.dev/f/lib/trivial/compare/

C-style comparisons

a < b,  compare a b => -1
a == b, compare a b => 0
a > b,  compare a b => 1

# Inputs

`a`

: 1\. Function argument

`b`

: 2\. Function argument

# Type

```
compare :: a -> a -> Int
```

## Related cairns

- [[nix-reference]]
