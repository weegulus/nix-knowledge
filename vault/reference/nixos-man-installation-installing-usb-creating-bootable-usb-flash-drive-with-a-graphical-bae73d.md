---
source: cairns/nixos-man-installation-installing-usb-creating-bootable-usb-flash-drive-with-a-graphical-bae73d.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-installing-usb-creating-bootable-usb-flash-drive-with-a-graphical-bae73d

> NixOS manual, installation/installing-usb.section.md: Creating bootable USB flash drive with a graphical tool -- Etcher is a popular and user-friendly tool.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/installing-usb.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-booting-from-usb-graphical

## Creating bootable USB flash drive with a graphical tool {#sec-booting-from-usb-graphical}

Etcher is a popular and user-friendly tool. It works on Linux, Windows and macOS.

Download it from [balena.io](https://www.balena.io/etcher/), start the program,
select the downloaded NixOS ISO, then select the USB flash drive and flash it.

::: {.warning}
Etcher reports errors and usage statistics by default, which can be disabled in
the settings.
:::

An alternative is [USBImager](https://bztsrc.gitlab.io/usbimager),
which is very simple and does not connect to the internet. Download the version
with write-only (wo) interface for your system. Start the program,
select the image, select the USB flash drive and click "Write".

## Related cairns

- [[nix-reference]]
