+++
name = "nix-cli-hash-to-base64"
description = "nix hash to-base64 -- convert a hash to base-64 representation (deprecated, use `nix hash convert` instead)"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-hash-to-base64"]
related = ["nix-reference", "nix-cli-hash"]
status = "active"
verified = "2026-12-08"
+++

# nix hash to-base64

`nix hash to-base64 strings...`

convert a hash to base-64 representation (deprecated, use `nix hash convert` instead)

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

- `nix to-base64` (Deprecated, nix 2.35.6+jobserver (live))
- `nix to-base64` (Deprecated, nix 2.36.0)
- `nix to-base64` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix to-base64` (alias, lix 2.95.4)
- `nix to-base64` (alias, lix 2.96.0)
- `nix to-base64` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix to-base64` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--type` *hash-algo*: Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`). Can be omitted for SRI hashes.
