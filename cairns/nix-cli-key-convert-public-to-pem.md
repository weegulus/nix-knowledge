+++
name = "nix-cli-key-convert-public-to-pem"
description = "nix key convert-public-to-pem -- convert a public key read from standard input to PEM SubjectPublicKeyInfo format"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-key-convert-public-to-pem"]
related = ["nix-reference", "nix-cli-key"]
status = "active"
verified = "2026-12-08"
+++

# nix key convert-public-to-pem

`nix key convert-public-to-pem `

convert a public key read from standard input to PEM SubjectPublicKeyInfo format

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Convert a Nix public key to PEM:

  ```console
  # nix key convert-secret-to-public < secret-key \
    | nix key convert-public-to-pem
  -----BEGIN PUBLIC KEY-----
  …
  -----END PUBLIC KEY-----
  ```

* Convert a public key to PEM and decode it using OpenSSL:

  ```console
  # nix key convert-public-to-pem < public-key \
    | openssl pkey -pubin -text -noout
  ML-DSA-87 Public-Key:
  pub:
  …
  ```

# Description

This command reads a Nix public verification key (as produced by `nix key convert-secret-to-public`) from standard input and writes the corresponding PEM `SubjectPublicKeyInfo` to standard output. The key name is not included in the PEM output.
