---
source: cairns/nix-lib-misc-defaultmergearg.md
tags: [nix-ref-generated, nix-ref-lib, lib-misc-defaultmergearg, lib-defaultmergearg]
type: reference
status: active
verified: 2026-12-08
---

> lib.misc.defaultMergeArg -- defaultMergeArg lib.misc.defaultMergeArg Docs pulled from | This Revision | 16 minutes ago Deprecated Contribute Enhance the ecosystem with your expertise!

# lib.misc.defaultMergeArg

source: https://noogle.dev/f/lib/misc/defaultMergeArg/ (fetched 2026-12-08T03:41:05Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.defaultMergeArg`

### defaultMergeArg

## lib.misc.defaultMergeArg

Docs pulled from | This Revision | 16 minutes ago

Deprecated

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.defaultMergeArg

### Implementation

The following is the current implementation of this function.

```
x: y: if builtins.isAttrs y then y else (y x)

```

## Related cairns

- [[nix-reference]]
