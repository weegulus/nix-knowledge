---
source: cairns/nix-man-command-ref-conf-file-prefix-configuration-file.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-conf-file-prefix-configuration-file

> nix 2.35.6+jobserver (live) manual, command-ref/conf-file-prefix.md: Configuration file -- By default Nix reads settings from each of the following places.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/conf-file-prefix.md`
url: https://nix.dev/manual/nix/latest/command-ref/conf-file-prefix.html

## Configuration file

By default Nix reads settings from each of the following places.
Settings are applied on top of one another, so later settings overwrite earlier entries.

1. The system-wide configuration file `nix.conf` in the configuration directory.

   The configuration directory defaults to `${sysconfdir}/nix` (i.e. `/etc/nix` on most Unix systems) or `%PROGRAMDATA%\nix\conf` on Windows, and can be overridden with [`NIX_CONF_DIR`](./env-common.md#env-NIX_CONF_DIR).

   Values loaded in this file are not forwarded to the Nix daemon.
   The client assumes that the daemon has already loaded them.

1. If [`NIX_USER_CONF_FILES`](./env-common.md#env-NIX_USER_CONF_FILES) is set, then each path in the list will be loaded in reverse order.
   The list separator is `:` on Unix and `;` on Windows.

   Otherwise it will look for `nix.conf` in:

   - The [user configuration directory](./env-common.md#user-conf-dir)
   - On Unix additionally, `nix/nix.conf` under each directory in [`XDG_CONFIG_DIRS`](./env-common.md#env-XDG_CONFIG_DIRS)

1. If [`NIX_CONFIG`](./env-common.md#env-NIX_CONFIG) is set, its contents are treated as the contents of a configuration file.
   In particular, settings are separated by newlines, just as in the configuration file.

## Related cairns

- [[nix-reference]]
