---
source: cairns/nix-man-command-ref-nix-hash-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-hash-options

> nix 2.35.6+jobserver (live) manual, command-ref/nix-hash.md: Options -- - `--flat` Print the cryptographic hash of the contents of each regular file *path*.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-hash.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-hash.html

# Options

- `--flat`

  Print the cryptographic hash of the contents of each regular file *path*.
  That is, instead of computing
  the hash of the [Nix Archive (NAR)](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive) of *path*,
  just [directly hash](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-flat) *path* as is.
  This requires *path* to resolve to a regular file rather than directory.
  The result is identical to that produced by the GNU commands
  `md5sum` and `sha1sum`.

- `--base16`

  Print the hash in a hexadecimal representation (default).

- `--base32`

  Print the hash in [Nix32](https://nix.dev/manual/nix/latest/protocols/nix32.html) representation rather than hexadecimal.
  This representation is more compact and can be used in Nix
  expressions (such as in calls to `fetchurl`).

- `--base64`

  Similar to `--base32`, but print the hash in a [Base64](https://en.wikipedia.org/wiki/Base64) representation,
  which is more compact than the Nix32 one.

- `--sri`

  Print the hash in [SRI](https://nix.dev/manual/nix/latest/glossary.html#gloss-sri) format with Base64 encoding.
  The type of hash algorithm will be prepended to the hash string,
  followed by a hyphen (-) and the Base64 hash body.

- `--truncate`

  Truncate hashes longer than 160 bits (such as SHA-256) to 160 bits.

- `--type` *hashAlgo*

  Use the specified cryptographic hash algorithm, which can be one of
  `blake3`, `md5`, `sha1`, `sha256`, and `sha512`.

- `--to-base16`

  Don’t hash anything, but convert the [Nix32](https://nix.dev/manual/nix/latest/protocols/nix32.html) hash representation
  *hash* to hexadecimal.

- `--to-base32`

  Don’t hash anything, but convert the hexadecimal hash representation
  *hash* to [Nix32](https://nix.dev/manual/nix/latest/protocols/nix32.html).

- `--to-base64`

  Don’t hash anything, but convert the hexadecimal hash representation
  *hash* to Base64.

- `--to-sri`

  Don’t hash anything, but convert the hexadecimal hash representation
  *hash* to SRI.

## Related cairns

- [[nix-reference]]
