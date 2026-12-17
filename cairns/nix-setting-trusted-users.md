+++
name = "nix-setting-trusted-users"
description = "nix.conf setting trusted-users -- A list of user names, separated by whitespace."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trusted-users"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trusted-users

`trusted-users = ...` in nix.conf, `--trusted-users` / `--option trusted-users ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `["root"]` |  |
| nix 2.36.0 | yes | `["root"]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `["root"]` |  |
| lix 2.95.4 | yes | `["root"]` |  |
| lix 2.96.0 | yes | `["root"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `["root"]` |  |
| nixdram 2.36.0-4 | yes | `["root"]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `["root"]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of user names, separated by whitespace.
These users will have additional rights when connecting to the Nix daemon, such as the ability to specify additional [substituters](#conf-substituters), or to import unsigned realisations or unsigned input-addressed store objects.

You can also specify groups by prefixing names with `@`.
For instance, `@wheel` means all users in the `wheel` group.

> **Warning**
>
> Adding a user to `trusted-users` is essentially equivalent to giving that user root access to the system.
> For example, the user can access or replace store path contents that are critical for system security.

## doc (lix 2.95.4, lix 2.96.0)

A list of user names, separated by whitespace.
These users will have additional rights when connecting to the Nix daemon, such as the ability to specify additional [substituters](#conf-substituters), or to import unsigned [NARs](https://docs.lix.systems/manual/lix/stable/glossary.html#gloss-nar).

You can specify groups by prefixing group names with `@`, like `@wheel` for all
users in the `wheel` group.

Both primary and supplementary groups (when the platform supports it) are
considered when determining membership. Additionally, groups a user belongs to
in the user database (e.g. LDAP if configured) are also taken into account for
access control.

> **Warning**
>
> Adding a user to `trusted-users` is essentially equivalent to giving that user root access to the system.
> For example, the user can access or replace store path contents that are critical for system security.
