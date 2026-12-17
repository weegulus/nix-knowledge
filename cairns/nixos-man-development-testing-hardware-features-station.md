+++
name = "nixos-man-development-testing-hardware-features-station"
description = "NixOS manual, development/testing-hardware-features.section.md: Station -- A node like this acts as a wireless client."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/testing-hardware-features.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-wifi-station

### Station {#sec-nixos-test-wifi-station}

A node like this acts as a wireless client.

```nix
{
  station =
    { config, ... }:
    {
      networking.interfaces.eth1.ipv4.addresses = lib.mkForce [
        {
          address = "192.168.1.3";
          prefixLength = 24;
        }
      ];
      networking.wireless = {
        # No, really, we want it enabled!
        enable = lib.mkOverride 0 true;
        interfaces = [ "wlan0" ];
        networks = {
          "NixOS Test Wi-Fi Network" = {
            psk = "supersecret";
            authProtocols = [ "SAE" ];
          };
        };
      };
      services.vwifi = {
        module = {
          enable = true;
          macPrefix = "74:F8:F6:00:02";
        };
        client = {
          enable = true;
          serverAddress = "192.168.1.2";
        };
      };
    };
}
```
