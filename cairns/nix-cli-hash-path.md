+++
name = "nix-cli-hash-path"
description = "nix hash path -- print cryptographic hash of the NAR serialisation of a path"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-hash-path"]
related = ["nix-reference", "nix-cli-hash"]
status = "active"
verified = "2026-12-08"
+++

# nix hash path

`nix hash path paths...`

print cryptographic hash of the NAR serialisation of a path

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## aliases

- `nix hash-path` (Deprecated, nix 2.35.6+jobserver (live))
- `nix hash-path` (Deprecated, nix 2.36.0)
- `nix hash-path` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix hash-path` (alias, lix 2.95.4)
- `nix hash-path` (alias, lix 2.96.0)
- `nix hash-path` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix hash-path` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--algo` *hash-algo*: Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`). [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--base16` : Print the hash in base-16 format.
- `--base32` : Print the hash in base-32 (Nix-specific) format.
- `--base64` : Print the hash in base-64 format.
- `--format` *hash-format*: Hash format (`base16`, `nix32`, `base64`, `sri`). Default: `sri`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--mode` *file-ingestion-method*: How to compute the hash of the input. One of: - `nar` (the default): Serialises the input as a Nix Archive and passes that to the hash function. - `flat`: Assumes that the input is a single file and directly passes it to the hash function. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--sri` : Print the hash in SRI format.
- `--type` *hash-algo*: Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`).
