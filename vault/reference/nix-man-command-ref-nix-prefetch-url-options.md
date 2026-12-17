---
source: cairns/nix-man-command-ref-nix-prefetch-url-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-prefetch-url-options

> nix 2.35.6+jobserver (live) manual, command-ref/nix-prefetch-url.md: Options -- - `--type` *hashAlgo* Use the specified cryptographic hash algorithm, which can be one of `blake3`, `md5`, `sha1`, `sha256`, and `sha512`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-prefetch-url.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-prefetch-url.html

# Options

- `--type` *hashAlgo*

  Use the specified cryptographic hash algorithm,
  which can be one of `blake3`, `md5`, `sha1`, `sha256`, and `sha512`.
  The default is `sha256`.

- `--print-path`

  Print the store path of the downloaded file on standard output.

- `--unpack`

  Unpack the archive (which must be a tarball or zip file) and add the
  result to the Nix store. The resulting hash can be used with
  functions such as Nixpkgs’s `fetchzip` or `fetchFromGitHub`.

- `--executable`

  Set the executable bit on the downloaded file.

- `--name` *name*

  Override the name of the file in the Nix store. By default, this is
  `hash-basename`, where *basename* is the last component of *url*.
  Overriding the name is necessary when *basename* contains characters
  that are not allowed in Nix store paths.

## Related cairns

- [[nix-reference]]
