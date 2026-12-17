+++
name = "nix-lib-attrsets-dontrecurseintoattrs"
description = "lib.attrsets.dontRecurseIntoAttrs -- Undo the effect of `recurseIntoAttrs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-dontrecurseintoattrs", "lib-dontrecurseintoattrs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.dontRecurseIntoAttrs

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2226` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.dontRecurseIntoAttrs`

noogle: https://noogle.dev/f/lib/attrsets/dontRecurseIntoAttrs/

Undo the effect of `recurseIntoAttrs`.

# Inputs

`attrs`

: An attribute set to not scan for derivations.

# Type

```
dontRecurseIntoAttrs :: AttrSet -> AttrSet
```
