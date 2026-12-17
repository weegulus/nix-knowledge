---
source: cairns/manix-man-installation-env-variables-nix-installer.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-installation-env-variables-nix-installer

> manix 2.37.0pre-5cc4538 manual, installation/env-variables.md: Nix Installer -- Pass `--ssl-cert-file /etc/ssl/my-certificate-bundle.crt` after `install` to set `ssl-cert-file` in `/etc/nix/nix.custom.conf`.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/installation/env-variables.md`

## Nix Installer

Pass `--ssl-cert-file /etc/ssl/my-certificate-bundle.crt` after `install` to set
`ssl-cert-file` in `/etc/nix/nix.custom.conf`.
Keep the bundle at that path so Nix can read it.
The initial downloads must also trust the certificate.
If you use curl, export
`CURL_CA_BUNDLE=/etc/ssl/my-certificate-bundle.crt` before running the installation command.

## Related cairns

- [[nix-reference]]
