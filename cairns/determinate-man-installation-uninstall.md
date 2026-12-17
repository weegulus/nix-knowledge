+++
name = "determinate-man-installation-uninstall"
description = "determinate 3.24.5-main.59ec5e4 manual, installation/uninstall.md: Uninstalling Nix -- To uninstall Determinate Nix, use the uninstallation utility built into the [Determinate Nix Installer][installer]:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/installation/uninstall.md`

# Uninstalling Nix

To uninstall Determinate Nix, use the uninstallation utility built into the [Determinate Nix Installer][installer]:

```console
$ /nix/nix-installer uninstall
```

If you're certain that you want to uninstall, you can skip the confirmation step:

```console
$ /nix/nix-installer uninstall --no-confirm
```

[installer]: https://github.com/DeterminateSystems/nix-installer
