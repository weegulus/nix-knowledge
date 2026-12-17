+++
name = "nix-setting-netrc-file"
description = "nix.conf setting netrc-file -- If set to an absolute path to a `netrc` file, Nix uses the HTTP authentication credentials in this file when trying to download from a remote host through HTTP or HTTPS."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-netrc-file"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: netrc-file

`netrc-file = ...` in nix.conf, `--netrc-file` / `--option netrc-file ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"/etc/nix/netrc"` |  |
| nix 2.36.0 | yes | `"/etc/nix/netrc"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"/etc/nix/netrc"` |  |
| lix 2.95.4 | yes | `"/etc/nix/netrc"` |  |
| lix 2.96.0 | yes | `"/etc/nix/netrc"` |  |
| manix 2.37.0pre-5cc4538 | yes | `"/etc/nix/netrc"` |  |
| nixdram 2.36.0-4 | yes | `"/etc/nix/netrc"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"/etc/nix/netrc"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to an absolute path to a `netrc` file, Nix uses the HTTP
authentication credentials in this file when trying to download from
a remote host through HTTP or HTTPS. Defaults to
`$NIX_CONF_DIR/netrc`.

The `netrc` file consists of a list of accounts in the following
format:

    machine my-machine
    login my-username
    password my-password

For the exact syntax, see [the `curl`
documentation](https://ec.haxx.se/usingcurl-netrc.html).

> **Note**
>
> This must be an absolute path, and `~` is not resolved. For
> example, `~/.netrc` won't resolve to your home directory's
> `.netrc`.

## doc (lix 2.95.4, lix 2.96.0)

If set to an absolute path to a `netrc` file, Lix will use the HTTP
authentication credentials in this file when trying to download from
a remote host through HTTP or HTTPS.

The `netrc` file consists of a list of accounts in the following
format:

    machine my-machine
    login my-username
    password my-password

For the exact syntax, see [the `curl`
documentation](https://everything.curl.dev/usingcurl/netrc.html).

> **Note**
>
> This must be an absolute path, and `~` is not resolved. For
> example, `~/.netrc` won't resolve to your home directory's
> `.netrc`.

Defaults to `$NIX_CONF_DIR/netrc`.
The default shown below is only accurate when the value of `NIX_CONF_DIR` has not been overridden at build time or using the environment variable.
