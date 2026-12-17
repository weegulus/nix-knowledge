---
source: cairns/nixos-man-development-testing-hardware-features-wi-fi.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-testing-hardware-features-wi-fi

> NixOS manual, development/testing-hardware-features.section.md: Wi-Fi -- Use `services.vwifi` to set up a virtual Wi-Fi physical layer.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/testing-hardware-features.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-wifi

## Wi-Fi {#sec-nixos-test-wifi}

Use `services.vwifi` to set up a virtual Wi-Fi physical layer. Create at least two nodes
for this kind of test: one with vwifi active, and either a station or an access point.
Give each a static IP address on the test network so they will never collide.
This module likely supports other topologies too; document them if you make one.

This NixOS module leverages [vwifi](https://github.com/Raizo62/vwifi). Read the
upstream repository's documentation for more information.

## Related cairns

- [[nix-reference]]
