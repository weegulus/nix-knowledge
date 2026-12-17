---
source: cairns/nixos-man-development-option-def-setting-priorities.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-def-setting-priorities

> NixOS manual, development/option-def.section.md: Setting Priorities -- A module can override the definitions of an option in other modules by setting an *override priority*.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-def.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-option-definitions-setting-priorities

## Setting Priorities {#sec-option-definitions-setting-priorities}

A module can override the definitions of an option in other modules by
setting an *override priority*. All option definitions that do not have the lowest
priority value are discarded. By default, option definitions have
priority 100 and option defaults have priority 1500.
You can specify an explicit priority by using `mkOverride`, e.g.

```nix
{ services.openssh.enable = mkOverride 10 false; }
```

This definition causes all other definitions with priorities above 10 to
be discarded. The function `mkForce` is equal to `mkOverride 50`, and
`mkDefault` is equal to `mkOverride 1000`.

## Related cairns

- [[nix-reference]]
