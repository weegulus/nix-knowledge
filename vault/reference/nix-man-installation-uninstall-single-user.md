---
source: cairns/nix-man-installation-uninstall-single-user.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-uninstall-single-user

> nix 2.35.6+jobserver (live) manual, installation/uninstall.md: Single User -- To remove a single-user installation of Nix, run:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/uninstall.md`
url: https://nix.dev/manual/nix/latest/installation/uninstall.html

## Single User

To remove a [single-user installation](./installing-binary.md#single-user-installation) of Nix, run:

```console
rm -rf /nix ~/.nix-channels ~/.nix-defexpr ~/.nix-profile ~/.local/share/nix ~/.local/state/nix ~/.cache/nix
```
You might also want to manually remove references to Nix from your `~/.profile`.

## Related cairns

- [[nix-reference]]
