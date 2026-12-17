---
source: cairns/nix-man-installation-index-multi-user.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-index-multi-user

> nix 2.35.6+jobserver (live) manual, installation/index.md: Multi-user -- This installation offers better sharing, improved isolation, and more security over a single user installation.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/index.md`
url: https://nix.dev/manual/nix/latest/installation/index.html

## Multi-user

This installation offers better sharing, improved isolation, and more security
over a single user installation.

This option requires either:

* Linux running systemd, with SELinux disabled
* MacOS

> **Updating to macOS 15 Sequoia**
>
> If you recently updated to macOS 15 Sequoia and are getting
> ```console
> error: the user '_nixbld1' in the group 'nixbld' does not exist
> ```
> when running Nix commands, refer to GitHub issue [NixOS/nix#10892](https://github.com/NixOS/nix/issues/10892) for instructions to fix your installation without reinstalling.

```console
$ curl -L https://nixos.org/nix/install | sh -s -- --daemon
```

## Related cairns

- [[nix-reference]]
