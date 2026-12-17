+++
name = "nix-setting-environment"
description = "nix.conf setting environment -- Extra environments variables to use."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-environment"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: environment

`environment = ...` in nix.conf, `--environment` / `--option environment ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | yes | `[]` |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (nixdram 2.36.0-4)

Extra environments variables to use. A list of items, each in the
format of:

- `name=value`: Set environment variable `name` to `value`.
- `name`: Inherit environment variable `name` from current
  environment.

If the user is trusted (see `trusted-users` option), the daemon will
also have these environment variables set.

This option is useful for, e.g., setting `https_proxy` for
fixed-output derivations and substituter downloads in a multi-user
Nix installation.
