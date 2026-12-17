+++
name = "nix-setting-tarball-ttl"
description = "nix.conf setting tarball-ttl -- The number of seconds a downloaded tarball is considered fresh."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-tarball-ttl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: tarball-ttl

`tarball-ttl = ...` in nix.conf, `--tarball-ttl` / `--option tarball-ttl ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `3600` |  |
| nix 2.36.0 | yes | `3600` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `3600` |  |
| lix 2.95.4 | yes | `3600` |  |
| lix 2.96.0 | yes | `3600` |  |
| manix 2.37.0pre-5cc4538 | yes | `3600` |  |
| nixdram 2.36.0-4 | yes | `3600` |  |
| nixsuper 2.35.0pre-b327961 | yes | `3600` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The number of seconds a downloaded tarball is considered fresh. If
the cached tarball is stale, Nix checks whether it is still up
to date using the ETag header. Nix downloads a new version if
the ETag header is unsupported, or the cached ETag doesn't match.

Setting the TTL to `0` forces Nix to always check if the tarball is
up to date.

Nix caches tarballs in `$XDG_CACHE_HOME/nix/tarballs`.

Files fetched via `NIX_PATH`, `fetchGit`, `fetchMercurial`,
`fetchTarball`, and `fetchurl` respect this TTL.

## doc (lix 2.95.4, lix 2.96.0)

The number of seconds a downloaded tarball is considered fresh. If
the cached tarball is stale, Lix will check whether it is still up
to date using the ETag header. Lix will download a new version if
the ETag header is unsupported, or the cached ETag doesn't match.

Setting the TTL to `0` forces Lix to always check if the tarball is
up to date.

Lix caches tarballs in `$XDG_CACHE_HOME/nix/tarballs`.

Files fetched via `NIX_PATH`, `fetchGit`, `fetchMercurial`,
`fetchTarball`, and `fetchurl` respect this TTL.
