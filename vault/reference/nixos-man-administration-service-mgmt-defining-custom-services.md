---
source: cairns/nixos-man-administration-service-mgmt-defining-custom-services.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-service-mgmt-defining-custom-services

> NixOS manual, administration/service-mgmt.chapter.md: Defining custom services -- You can define services by adding them to `systemd.services`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/service-mgmt.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sect-nixos-systemd-custom-services

### Defining custom services {#sect-nixos-systemd-custom-services}

You can define services by adding them to `systemd.services`:

```nix
{
  systemd.services.myservice = {
    after = [ "network-online.target" ];
    requires = [ "network-online.target" ];

    before = [ "multi-user.target" ];
    wantedBy = [ "multi-user.target" ];

    serviceConfig = {
      ExecStart = "...";
    };
  };
}
```

If you want to specify a multi-line script for `ExecStart`,
you may want to use `pkgs.writeShellScript`.

## Related cairns

- [[nix-reference]]
