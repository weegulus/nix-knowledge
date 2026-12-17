---
source: cairns/nix-man-command-ref-env-common-user-directories.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-env-common-user-directories

> nix 2.35.6+jobserver (live) manual, command-ref/env-common.md: User Directories -- Nix supports per-user configuration, state, and cache directories.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`
url: https://nix.dev/manual/nix/latest/command-ref/env-common.html

## User Directories

Nix supports per-user **configuration**, **state**, and **cache** directories.
The following environment variables override the locations for these directories:

- [user configuration directory]{#user-conf-dir}: [`NIX_CONFIG_HOME`]{#env-NIX_CONFIG_HOME}
- user state directory: [`NIX_STATE_HOME`]{#env-NIX_STATE_HOME}
- user cache directory: [`NIX_CACHE_HOME`]{#env-NIX_CACHE_HOME}

When these are not set, the defaults depend on the platform:

- On Unix, the [XDG base directories](#xdg-base-directories): `$XDG_CONFIG_HOME/nix`, `$XDG_STATE_HOME/nix`, `$XDG_CACHE_HOME/nix`
- On Windows, the [Windows Known Folders](#known-folders): `%APPDATA%\nix\config`, `%LOCALAPPDATA%\nix\state`, `%LOCALAPPDATA%\nix\cache`

[`use-xdg-base-directories`]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-use-xdg-base-directories

For backwards compatibility, legacy Nix commands (e.g. `nix-env`, `nix-channel`) use dotfiles in `$HOME` instead of these directories unless [`use-xdg-base-directories`] is enabled.
[New Nix commands](https://nix.dev/manual/nix/latest/command-ref/new-cli/nix.html) (experimental) use the proper directories by default.

When [`use-xdg-base-directories`] is enabled, the configuration directory is resolved as:

1. `$NIX_CONFIG_HOME`, if it is defined
2. Otherwise, the platform default (e.g. `$XDG_CONFIG_HOME/nix` on Unix)

Likewise for the state and cache directories.

## Related cairns

- [[nix-reference]]
