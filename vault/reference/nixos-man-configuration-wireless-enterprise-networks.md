---
source: cairns/nixos-man-configuration-wireless-enterprise-networks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-wireless-enterprise-networks

> NixOS manual, configuration/wireless.section.md: Enterprise networks -- Networks with more sophisticated authentication protocols can be configured using the free-form `auth` option, for example:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/wireless.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-wireless-enterprise

## Enterprise networks {#sec-wireless-enterprise}

Networks with more sophisticated authentication protocols can be configured
using the free-form `auth` option, for example:

```
{
  networking.wireless.networks = {
    eduroam.auth = ''
      key_mgmt=WPA-EAP
      eap=PEAP
      identity="alice.smith@example.com"
      password="veryLongPassword$!3"
      ca_cert="/etc/wpa_supplicant/eduroam.pem"
    '';
  };
}
```

For examples and a list of available options, see the
[wpa_supplicant.conf(5)](man:wpa_supplicant.conf(5)) man page.

::: {.warning}
By default, security hardening measures that limit access to files, devices and
network capabilities are applied to the wpa_supplicant daemon.

Certificates and other files supplied here need to be readable by the
`wpa_supplicant` user; it is therefore recommended to store them in the
`/etc/wpa_supplicant` directory.

With [](#opt-networking.wireless.pkcs11.enable), the default tpm2-pkcs11
database directory `/etc/tpm2_pkcs11` is available inside the sandbox. A
database in another location must be added explicitly:
```nix
{ systemd.services.wpa_supplicant.serviceConfig.BindPaths = [ "/var/lib/tpm2_pkcs11" ]; }
```

If your network authentication protocol requires other access that cannot be
granted explicitly, you may have to disable security hardening with
```nix
{ networking.wireless.enableHardening = false; }
```

This setting also applies to networks configured from NetworkManager, unless
the WiFi [backend](#opt-networking.networkmanager.wifi.backend) in use is not
wpa_supplicant.
:::

## Related cairns

- [[nix-reference]]
