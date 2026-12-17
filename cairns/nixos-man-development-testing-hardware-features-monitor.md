+++
name = "nixos-man-development-testing-hardware-features-monitor"
description = "NixOS manual, development/testing-hardware-features.section.md: Monitor -- When the monitor mode interface is enabled, this node will receive all packets broadcast by all other nodes through the spy interface."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/testing-hardware-features.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-wifi-monitor

### Monitor {#sec-nixos-test-wifi-monitor}

When the monitor mode interface is enabled, this node will receive
all packets broadcast by all other nodes through the spy interface.

```nix
{
  monitor =
    { config, ... }:
    {
      networking.interfaces.eth1.ipv4.addresses = lib.mkForce [
        {
          address = "192.168.1.4";
          prefixLength = 24;
        }
      ];

      services.vwifi = {
        module = {
          enable = true;
          macPrefix = "74:F8:F6:00:03";
        };
        client = {
          enable = true;
          spy = true;
          serverAddress = "192.168.1.2";
        };
      };
    };
}
```
