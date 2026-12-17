---
source: cairns/nix-man-command-ref-env-common-unix-xdg-base-directories.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-env-common-unix-xdg-base-directories

> nix 2.35.6+jobserver (live) manual, command-ref/env-common.md: Unix: XDG Base Directories -- The [XDG Base Directory Specification] defines standard locations for user-specific configuration, state, and cache files on Unix systems.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`
url: https://nix.dev/manual/nix/latest/command-ref/env-common.html#xdg-base-directories

### Unix: XDG Base Directories {#xdg-base-directories}

The [XDG Base Directory Specification] defines standard locations for user-specific configuration, state, and cache files on Unix systems.

[XDG Base Directory Specification]: https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html

The following environment variables are used:

- [`XDG_CONFIG_HOME`]{#env-XDG_CONFIG_HOME} (default `~/.config`)
- [`XDG_STATE_HOME`]{#env-XDG_STATE_HOME} (default `~/.local/state`)
- [`XDG_CACHE_HOME`]{#env-XDG_CACHE_HOME} (default `~/.cache`)
- [`XDG_CONFIG_DIRS`]{#env-XDG_CONFIG_DIRS} (default `/etc/xdg`) — colon-separated list of additional configuration base directories, searched after `XDG_CONFIG_HOME`

## Related cairns

- [[nix-reference]]
