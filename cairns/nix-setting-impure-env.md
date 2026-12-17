+++
name = "nix-setting-impure-env"
description = "nix.conf setting impure-env -- A list of items, each in the format of: - `name=value`: Set environment variable `name` to `value`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-impure-env"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: impure-env

`impure-env = ...` in nix.conf, `--impure-env` / `--option impure-env ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `{}` | `configurable-impure-env` |
| nix 2.36.0 | yes | `{}` | `configurable-impure-env` |
| determinate 3.24.5-main.59ec5e4 | yes | `{}` | `configurable-impure-env` |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `{}` | `configurable-impure-env` |
| nixdram 2.36.0-4 | yes | `{}` | `configurable-impure-env` |
| nixsuper 2.35.0pre-b327961 | yes | `{}` | `configurable-impure-env` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of items, each in the format of:

- `name=value`: Set environment variable `name` to `value`.

If the user is trusted (see `trusted-users` option), when building
a fixed-output derivation, environment variables set in this option
is passed to the builder if they are listed in [`impureEnvVars`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-impureEnvVars).

This option is useful for, e.g., setting `https_proxy` for
fixed-output derivations and in a multi-user Nix installation, or
setting private access tokens when fetching a private repository.
