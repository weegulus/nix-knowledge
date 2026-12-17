---
source: cairns/manix-man-installation-uninstall.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-installation-uninstall

> manix 2.37.0pre-5cc4538 manual, installation/uninstall.md: Nix Installer -- If you installed Nix with the Nix Installer, run:

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/installation/uninstall.md`

## Nix Installer

If you installed Nix with the [Nix Installer](https://github.com/NixOS/nix-installer), run:

```console
$ /nix/nix-installer uninstall
```

The installer reads the installation receipt at `/nix/receipt.json` and shows the actions it will undo.
Confirming removes the Nix installation, including the Nix store.
The instructions below apply to installations made with the shell installer.

## Related cairns

- [[nix-reference]]
