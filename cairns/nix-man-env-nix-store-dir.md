+++
name = "nix-man-env-nix-store-dir"
description = "nix 2.35.6+jobserver (live) environment variable NIX_STORE_DIR -- Overrides the location of the Nix store."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-nix-store-dir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: NIX_STORE_DIR

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-NIX_STORE_DIR">[`NIX_STORE_DIR`](#env-NIX_STORE_DIR)</span>

  Overrides the location of the Nix store.
  On Unix, the default is `/nix/store`, set at compile time by the `libstore:store-dir` build option.
  On Windows, there is no compile-time setting; the default is `%PROGRAMDATA%\nix\store`, determined at runtime using the [`%PROGRAMDATA%` Known Folder](#known-folders).

  See the [Store Types] chapter; each store has a `store` setting linking back to this as its default.
