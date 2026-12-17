---
source: cairns/lix-man-command-ref-env-common-xdg-base-directories.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-command-ref-env-common-xdg-base-directories

> lix 2.96.0 manual, command-ref/env-common.md: XDG Base Directories -- Lix follows the [XDG Base Directory Specification].

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/command-ref/env-common.md`

## XDG Base Directories

Lix follows the [XDG Base Directory Specification].

For backwards compatibility, commands in Lix will follow the standard only when [`use-xdg-base-directories`] is enabled.
[New Nix commands](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix.html) (experimental) conform to the standard by default.

The following environment variables are used to determine locations of various state and configuration files:

- `XDG_CONFIG_HOME` (default `~/.config`)
- `XDG_STATE_HOME` (default `~/.local/state`)
- `XDG_CACHE_HOME` (default `~/.cache`)


[XDG Base Directory Specification]: https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html
[`use-xdg-base-directories`]: https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-use-xdg-base-directories

## Related cairns

- [[nix-reference]]
