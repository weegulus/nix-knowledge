---
source: cairns/nixos-man-development-option-def-ordering-definitions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-def-ordering-definitions

> NixOS manual, development/option-def.section.md: Ordering Definitions -- It is also possible to influence the order in which the definitions for an option are merged by setting an *order priority* with `mkOrder`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-def.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-option-definitions-ordering

## Ordering Definitions {#sec-option-definitions-ordering}

It is also possible to influence the order in which the definitions for an option are
merged by setting an *order priority* with `mkOrder`. The default order priority is 1000.
The functions `mkBefore` and `mkAfter` are equal to `mkOrder 500` and `mkOrder 1500`, respectively.
As an example,

```nix
{ hardware.firmware = mkBefore [ myFirmware ]; }
```

This definition ensures that `myFirmware` comes before other unordered
definitions in the final list value of `hardware.firmware`.

Note that this is different from [override priorities](#sec-option-definitions-setting-priorities):
setting an order does not affect whether the definition is included or not.

## Related cairns

- [[nix-reference]]
