---
source: cairns/nix-man-installation-upgrading-macos-multi-user.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-upgrading-macos-multi-user

> nix 2.35.6+jobserver (live) manual, installation/upgrading.md: macOS multi-user --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/upgrading.md`
url: https://nix.dev/manual/nix/latest/installation/upgrading.html

## macOS multi-user

```console
$ sudo nix-env --install --file '<nixpkgs>' --attr nix cacert -I nixpkgs=channel:nixpkgs-unstable
$ sudo launchctl remove org.nixos.nix-daemon
$ sudo launchctl load /Library/LaunchDaemons/org.nixos.nix-daemon.plist
```

## Related cairns

- [[nix-reference]]
