---
source: cairns/nixpkgs-man-packages-linux-edit-compile-run-loop-when-developing-mellanox-dri-6e1e3e.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-linux-edit-compile-run-loop-when-developing-mellanox-dri-6e1e3e

> nixpkgs manual, packages/linux.section.md: Edit-compile-run loop when developing `mellanox` drivers --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/linux.section.md`

# Edit-compile-run loop when developing `mellanox` drivers

```ShellSession
$ nix-build '<nixpkgs>' -A linuxPackages.kernel.dev
$ nix-shell '<nixpkgs>' -A linuxPackages.kernel
$ unpackPhase
$ cd linux-*
$ make -C $dev/lib/modules/*/build M=$(pwd)/drivers/net/ethernet/mellanox modules
# insmod ./drivers/net/ethernet/mellanox/mlx5/core/mlx5_core.ko
```

:::

## Related cairns

- [[nix-reference]]
