+++
name = "nix-setting-secret-key-files"
description = "nix.conf setting secret-key-files -- A whitespace-separated list of files containing secret (private) keys."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-secret-key-files"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: secret-key-files

`secret-key-files = ...` in nix.conf, `--secret-key-files` / `--option secret-key-files ...` on the command line.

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

A whitespace-separated list of files containing secret (private)
keys. These are used to sign locally-built paths. They can be
generated using `nix-store --generate-binary-cache-key`. The
corresponding public key can be distributed to other users, who
can add it to `trusted-public-keys` in their `nix.conf`.
