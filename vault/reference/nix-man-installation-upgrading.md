---
source: cairns/nix-man-installation-upgrading.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-upgrading

> nix 2.35.6+jobserver (live) manual, installation/upgrading.md: Upgrading Nix -- Note These upgrade instructions apply where Nix was installed following the installation instructions in this manual.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/upgrading.md`
url: https://nix.dev/manual/nix/latest/installation/upgrading.html

# Upgrading Nix

> **Note**
>
> These upgrade instructions apply where Nix was installed following the [installation instructions in this manual](./index.md).

Check which Nix version will be installed, for example from one of the [release channels](http://channels.nixos.org/) such as `nixpkgs-unstable`:

```console
$ nix-shell -p nix -I nixpkgs=channel:nixpkgs-unstable --run "nix --version"
nix (Nix) 2.18.1
```

> **Warning**
>
> Writing to the [local store](https://nix.dev/manual/nix/latest/store/types/local-store.html) with a newer version of Nix, for example by building derivations with [`nix-build`](https://nix.dev/manual/nix/latest/command-ref/nix-build.html) or [`nix-store --realise`](https://nix.dev/manual/nix/latest/command-ref/nix-store/realise.html), may change the database schema!
> Reverting to an older version of Nix may therefore require purging the store database before it can be used.

## Related cairns

- [[nix-reference]]
