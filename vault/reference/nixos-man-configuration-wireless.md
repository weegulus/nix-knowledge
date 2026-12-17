---
source: cairns/nixos-man-configuration-wireless.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-wireless

> NixOS manual, configuration/wireless.section.md: Wireless Networks -- For a desktop installation using NetworkManager (e.g., GNOME or KDE), you should make sure the user is in the `networkmanager` group and you can just configu...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/wireless.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-wireless

# Wireless Networks {#sec-wireless}

For a desktop installation using NetworkManager (e.g., GNOME or KDE), you should
make sure the user is in the `networkmanager` group and you can just configure
wireless networks from the Settings app.
It is also possible to declare (some) wireless networks from the NixOS
configuration with [](#opt-networking.networkmanager.ensureProfiles.profiles).

Alternatively, without NetworkManager, you can configure wireless networks
using wpa_supplicant by setting

```nix
{ networking.wireless.enable = true; }
```

By default, wpa_supplicant will manage the first wireless interface that becomes
available. It is however recommended to set the desired interface name with
[](#opt-networking.wireless.interfaces), as it is more reliable.

If multiple interfaces are set, NixOS will create a separate systemd service
for each one of them, for example:

```nix
{
  networking.wireless.interfaces = [
    "wlan0"
    "wlan1"
  ];
}
```

results in `wpa_supplicant-wlan0.service` and `wpa_supplicant-wlan1.service`.

## Related cairns

- [[nix-reference]]
