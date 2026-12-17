---
source: cairns/determinate-man-protocols-flake-schemas-roles.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-flake-schemas-roles

> determinate 3.24.5-main.59ec5e4 manual, protocols/flake-schemas.md: Roles -- Roles allow schemas to declare what commands operate on them.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/flake-schemas.md`

# Roles

Roles allow schemas to declare what commands operate on them. For instance, to have the `nix build` command build a flake output, the schema should declare:
```nix
roles.nix-build = { };
```

The following roles are used by various Nix commands:

* `nix-build`: Used by `nix build`, `nix shell`, and `nix develop`.
* `nix-bundler`: Denotes bundler functions used by `nix bundle`.
* `nix-develop`: Used by `nix develop`.
* `nix-fmt`: Used by `nix formatter`.
* `nix-run`: Used by `nix run` and `nix bundle`.
* `nix-search`: Denotes an output that will be searched by `nix search`.
* `nix-template`: Used by `nix flake init` and `nix flake new`.

Tools are free to define new roles. For instance, instead of hard-coding a flake output type like `nixosConfigurations`, `nixos-rebuild --flake` could use any flake output that implements a `nixos-configuration` role.

## Related cairns

- [[nix-reference]]
