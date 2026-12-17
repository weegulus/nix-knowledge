+++
name = "nix-setting-trusted-substituters"
description = "nix.conf setting trusted-substituters -- A list of Nix store URLs, separated by whitespace."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trusted-substituters", "trusted-binary-caches"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trusted-substituters

`trusted-substituters = ...` in nix.conf, `--trusted-substituters` / `--option trusted-substituters ...` on the command line.

aliases: `trusted-binary-caches`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `[]` |  |
| nix 2.36.0 | yes | `[]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `[]` |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | yes | `[]` |  |
| nixdram 2.36.0-4 | yes | `[]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `[]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of [Nix store URLs](https://nix.dev/manual/nix/latest/store/types/index.html#store-url-format), separated by whitespace.
These are not used by default, but users of the Nix daemon can enable them by specifying [`substituters`](#conf-substituters).

Unprivileged users (those set in only [`allowed-users`](#conf-allowed-users) but not [`trusted-users`](#conf-trusted-users)) can pass as `substituters` only those URLs listed in `trusted-substituters`.
