+++
name = "determinate-man-introduction-installing"
description = "determinate 3.24.5-main.59ec5e4 manual, introduction.md: Installing -- We recommend that macOS users install Determinate Nix using our graphical installer, [Determinate.pkg][pkg]."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/introduction.md`

## Installing

We recommend that macOS users install Determinate Nix using our graphical installer, [Determinate.pkg][pkg].
For Linux and Windows Subsystem for Linux (WSL) users:

```console
curl --proto '=https' --tlsv1.2 -sSf -L https://install.determinate.systems/nix | \
  sh -s -- install
```
