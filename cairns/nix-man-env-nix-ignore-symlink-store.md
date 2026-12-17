+++
name = "nix-man-env-nix-ignore-symlink-store"
description = "nix 2.35.6+jobserver (live) environment variable NIX_IGNORE_SYMLINK_STORE -- Normally, the Nix store directory (typically `/nix/store`) is not allowed to contain any symlink components."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-nix-ignore-symlink-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: NIX_IGNORE_SYMLINK_STORE

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-NIX_IGNORE_SYMLINK_STORE">[`NIX_IGNORE_SYMLINK_STORE`](#env-NIX_IGNORE_SYMLINK_STORE)</span>

  Normally, the Nix store directory (typically `/nix/store`) is not
  allowed to contain any symlink components. This is to prevent
  “impure” builds. Builders sometimes “canonicalise” paths by
  resolving all symlink components. Thus, builds on different machines
  (with `/nix/store` resolving to different locations) could yield
  different results. This is generally not a problem, except when
  builds are deployed to machines where `/nix/store` resolves
  differently. If you are sure that you’re not going to do that, you
  can set `NIX_IGNORE_SYMLINK_STORE` to `1`.

  Note that if you’re symlinking the Nix store so that you can put it
  on another file system than the root file system, on Linux you’re
  better off using `bind` mount points, e.g.,

  ```console
  $ mkdir /nix
  $ mount -o bind /mnt/otherdisk/nix /nix
  ```

  Consult the mount 8 manual page for details.
