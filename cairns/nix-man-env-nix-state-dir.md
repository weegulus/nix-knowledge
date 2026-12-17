+++
name = "nix-man-env-nix-state-dir"
description = "nix 2.35.6+jobserver (live) environment variable NIX_STATE_DIR -- Overrides the location of the Nix state directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-nix-state-dir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: NIX_STATE_DIR

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-NIX_STATE_DIR">[`NIX_STATE_DIR`](#env-NIX_STATE_DIR)</span>

  Overrides the location of the Nix state directory.
  On Unix, the default is `${localstatedir}/nix`, where `localstatedir` is a compile-time build option defaulting to `/nix/var`.
  On Windows, there is no compile-time setting; the default is `%PROGRAMDATA%\nix\state`, determined at runtime using the [`%PROGRAMDATA%` Known Folder](#known-folders).

  The [Local Store], [Local Daemon Store], and [Experimental SSH Store with filesystem mounted] have per-store settings that override this.
