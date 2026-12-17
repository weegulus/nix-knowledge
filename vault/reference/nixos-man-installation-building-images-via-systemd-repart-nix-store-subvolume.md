---
source: cairns/nixos-man-installation-building-images-via-systemd-repart-nix-store-subvolume.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-building-images-via-systemd-repart-nix-store-subvolume

> NixOS manual, installation/building-images-via-systemd-repart.chapter.md: Nix Store Subvolume -- Alternatively, you can create a Btrfs subvolume `/@nix-store` containing the Nix store and mount it on `/nix/store`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/building-images-via-systemd-repart.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-image-repart-store-subvolume

### Nix Store Subvolume {#sec-image-repart-store-subvolume}

Alternatively, you can create a Btrfs subvolume `/@nix-store` containing the
Nix store and mount it on `/nix/store`:

```nix
{
  fileSystems."/" = {
    device = "/dev/disk/by-partlabel/root";
    fsType = "btrfs";
    options = [ "subvol=/@" ];
  };

  fileSystems."/nix/store" = {
    device = "/dev/disk/by-partlabel/root";
    fsType = "btrfs";
    options = [ "subvol=/@nix-store" ];
  };

  image.repart.partitions = {
    "root" = {
      storePaths = [ config.system.build.toplevel ];
      nixStorePrefix = "/@nix-store";
      repartConfig = {
        Type = "root";
        Label = "root";
        Format = "btrfs";
        Subvolumes = "/@ /@nix-store";
        MakeDirectories = "/@ /@nix-store";
        # ...
      };
    };
  };
}
```

## Related cairns

- [[nix-reference]]
