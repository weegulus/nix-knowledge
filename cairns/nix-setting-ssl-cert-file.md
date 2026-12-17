+++
name = "nix-setting-ssl-cert-file"
description = "nix.conf setting ssl-cert-file -- The path of a file containing CA certificates used to authenticate `https://` downloads."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-ssl-cert-file"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: ssl-cert-file

`ssl-cert-file = ...` in nix.conf, `--ssl-cert-file` / `--option ssl-cert-file ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `(machine dependent)` |  |
| nix 2.36.0 | yes | `(machine dependent)` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `(machine dependent)` |  |
| lix 2.95.4 | yes | `"/etc/ssl/certs/ca-certificates.crt"` |  |
| lix 2.96.0 | yes | `"/etc/ssl/certs/ca-certificates.crt"` |  |
| manix 2.37.0pre-5cc4538 | yes | `(machine dependent)` |  |
| nixdram 2.36.0-4 | yes | `(machine dependent)` |  |
| nixsuper 2.35.0pre-b327961 | yes | `(machine dependent)` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The path of a file containing CA certificates used to
authenticate `https://` downloads. Nix by default uses
the first of the following files that exists:

1. `/etc/ssl/certs/ca-certificates.crt`
2. `/nix/var/nix/profiles/default/etc/ssl/certs/ca-bundle.crt`

The path can be overridden by the following environment
variables, in order of precedence:

1. `NIX_SSL_CERT_FILE`
2. `SSL_CERT_FILE`

## doc (lix 2.95.4, lix 2.96.0)

The path of a file containing CA certificates used to
authenticate `https://` downloads. Lix by default will use
the first of the following files that exists:

1. `/etc/ssl/certs/ca-certificates.crt`
2. `/nix/var/nix/profiles/default/etc/ssl/certs/ca-bundle.crt`

The path can be overridden by the following environment
variables, in order of precedence:

1. `NIX_SSL_CERT_FILE`
2. `SSL_CERT_FILE`
