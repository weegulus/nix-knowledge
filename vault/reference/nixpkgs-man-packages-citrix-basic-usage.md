---
source: cairns/nixpkgs-man-packages-citrix-basic-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-citrix-basic-usage

> nixpkgs manual, packages/citrix.section.md: Basic usage -- The tarball archive needs to be downloaded manually, as the license agreements of the vendor for Citrix Workspace needs to be accepted first.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/citrix.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-citrix-base

## Basic usage {#sec-citrix-base}

The tarball archive needs to be downloaded manually, as the license agreements of the vendor for [Citrix Workspace](https://www.citrix.com/downloads/workspace-app/linux/workspace-app-for-linux-latest.html) needs to be accepted first. Then run `nix-prefetch-url file://$PWD/linuxx64-$version.tar.gz`. With the archive available in the store, the package can be built and installed with Nix.

The package includes the `ctxcwalogd.service` user unit required by Citrix's logging tools.
To enable it on NixOS:

```nix
{
  systemd.packages = [ pkgs.citrix-workspace ];
  systemd.user.services.ctxcwalogd.wantedBy = [ "default.target" ];
}
```

For FUSE-based file transfer, enable the privileged helper on NixOS:

```nix
{
  programs.fuse.enable = true;
}
```

The package uses `/run/wrappers/bin/fusermount3` when it is available.

## Related cairns

- [[nix-reference]]
