---
source: cairns/nixpkgs-man-packages-packer-using-packer-with-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-packer-using-packer-with-plugins

> nixpkgs manual, packages/packer.section.md: Using Packer with plugins -- Packer's functionality is extended through plugins.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/packer.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-packer-with-plugins

## Using Packer with plugins {#sec-packer-with-plugins}

Packer's functionality is extended through
[plugins](https://developer.hashicorp.com/packer/docs/plugins). Rather than
letting Packer download plugins at runtime, you can build a Packer wrapper that
bundles the plugins you need with `packer.withPlugins`.

`packer.withPlugins` takes a function that receives the set of available plugins
and returns the list of plugins to include:

```nix
packer.withPlugins (ps: [ ps.docker ])
```

This produces a `packer` executable wrapped with the `PACKER_PLUGIN_PATH`
environment variable set, so the selected plugins are available without a
separate `packer plugins install` step.

For example, to get a development shell with Packer and the Docker plugin:

```nix
{
  pkgs ? import <nixpkgs> { },
}:

pkgs.mkShell {
  packages = [
    (pkgs.packer.withPlugins (ps: [ ps.docker ]))
  ];
}
```

Multiple plugins can be selected at once:

```nix
packer.withPlugins (ps: [
  ps.docker
  ps.qemu
])
```

## Related cairns

- [[nix-reference]]
