+++
name = "nix-setting-allowed-users"
description = "nix.conf setting allowed-users -- A list of user names, separated by whitespace."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allowed-users"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allowed-users

`allowed-users = ...` in nix.conf, `--allowed-users` / `--option allowed-users ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `["*"]` |  |
| nix 2.36.0 | yes | `["*"]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `["*"]` |  |
| lix 2.95.4 | yes | `["*"]` |  |
| lix 2.96.0 | yes | `["*"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `["*"]` |  |
| nixdram 2.36.0-4 | yes | `["*"]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `["*"]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of user names, separated by whitespace.
These users are allowed to connect to the Nix daemon.

You can specify groups by prefixing names with `@`.
For instance, `@wheel` means all users in the `wheel` group.
Also, you can allow all users by specifying `*`.

> **Note**
>
> Trusted users (set in [`trusted-users`](#conf-trusted-users)) can always connect to the Nix daemon.

## doc (lix 2.95.4, lix 2.96.0)

A list user names, separated by whitespace.
These users are allowed to connect to the Nix daemon.

You can specify groups by prefixing group names with `@`, like `@wheel` for all
users in the `wheel` group. To allow all users, use `*`.

Both primary and supplementary groups (when the platform supports it) are
considered when determining membership. Additionally, groups a user belongs to
in the user database (e.g. LDAP if configured) are also taken into account for
access control.

> **Note**
>
> Trusted users (set in [`trusted-users`](#conf-trusted-users)) can always connect to the Nix daemon.
