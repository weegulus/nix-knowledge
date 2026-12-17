+++
name = "nix-man-installation-upgrading-single-user-all-platforms"
description = "nix 2.35.6+jobserver (live) manual, installation/upgrading.md: Single-user all platforms --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/upgrading.md`
url: https://nix.dev/manual/nix/latest/installation/upgrading.html

## Single-user all platforms

```console
$ nix-env --install --file '<nixpkgs>' --attr nix cacert -I nixpkgs=channel:nixpkgs-unstable
```
