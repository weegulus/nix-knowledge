+++
name = "nix-cli-hash-file"
description = "nix hash file -- print cryptographic hash of a regular file"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-hash-file"]
related = ["nix-reference", "nix-cli-hash"]
status = "active"
verified = "2026-12-08"
+++

# nix hash file

`nix hash file paths...`

print cryptographic hash of a regular file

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

- `nix hash-file` (Deprecated, nix 2.35.6+jobserver (live))
- `nix hash-file` (Deprecated, nix 2.36.0)
- `nix hash-file` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix hash-file` (alias, lix 2.95.4)
- `nix hash-file` (alias, lix 2.96.0)
- `nix hash-file` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix hash-file` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--base16` : Print the hash in base-16 format.
- `--base32` : Print the hash in base-32 (Nix-specific) format.
- `--base64` : Print the hash in base-64 format.
- `--sri` : Print the hash in SRI format.
- `--type` *hash-algo*: Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`).
