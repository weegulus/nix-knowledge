---
source: cairns/nixos-man-installation-building-images-via-systemd-repart-nix-store-partition.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-images-via-systemd-repart-nix-store-partition

> NixOS manual, installation/building-images-via-systemd-repart.chapter.md: Nix Store Partition -- You can define a partition that only contains the Nix store and then mount it under `/nix/store`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-images-via-systemd-repart.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-image-repart-store-partition

### Nix Store Partition {#sec-image-repart-store-partition}

You can define a partition that only contains the Nix store and then mount it
under `/nix/store`. Because the `/nix/store` part of the paths is already
determined by the mount point, you have to set `nixStorePrefix = "/"` so
that `/nix/store` is stripped from the paths before copying them into the image.

```nix
{
  fileSystems."/nix/store".device = "/dev/disk/by-partlabel/nix-store";

  image.repart.partitions = {
    "store" = {
      storePaths = [ config.system.build.toplevel ];
      nixStorePrefix = "/";
      repartConfig = {
        Type = "linux-generic";
        Label = "nix-store";
        # ...
      };
    };
  };
}
```

## Related cairns

- [[nix-reference]]
