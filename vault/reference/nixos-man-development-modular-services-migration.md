---
source: cairns/nixos-man-development-modular-services-migration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-modular-services-migration

> NixOS manual, development/modular-services.md: Migration -- Many services could be migrated to the modular service system, but even when the modular service system is mature, it is not necessary to migrate all services.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/modular-services.md`
url: https://nixos.org/manual/nixos/unstable/#modular-service-migration

## Migration {#modular-service-migration}

Many services could be migrated to the modular service system, but even when the modular service system is mature, it is not necessary to migrate all services.
For instance, many system-wide services are a mandatory part of a desktop system, and it doesn't make sense to have multiple instances of them.
Moving their logic into separate Nix files may still be beneficial for the efficient evaluation of configurations that don't use those services, but that is a rather minor benefit, unless modular services potentially become the standard way to define services.

<!-- TODO example of a single-instance service -->

## Related cairns

- [[nix-reference]]
