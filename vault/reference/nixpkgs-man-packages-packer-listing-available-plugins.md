---
source: cairns/nixpkgs-man-packages-packer-listing-available-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-packer-listing-available-plugins

> nixpkgs manual, packages/packer.section.md: Listing available plugins -- The packaged plugins are exposed as the `packer.plugins` attribute set.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/packer.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-packer-list-plugins

## Listing available plugins {#sec-packer-list-plugins}

The packaged plugins are exposed as the `packer.plugins` attribute set. To list
every plugin available in your version of Nixpkgs, query its attribute names:

```ShellSession
$ nix eval nixpkgs#packer.plugins --apply builtins.attrNames
[ "docker" "qemu" ]
```

Without flakes:

```ShellSession
$ nix-env -f '<nixpkgs>' -qaP -A packer.plugins
packer.plugins.docker  packer-plugin-docker-1.1.2
packer.plugins.qemu    packer-plugin-qemu-1.1.4
```

The attribute name (for example `docker` or `qemu`) is what you pass to
`packer.withPlugins`.

Notes:

- `mkPackerPlugin` currently only supports `fetchFromGitHub` as the fetcher.

## Related cairns

- [[nix-reference]]
