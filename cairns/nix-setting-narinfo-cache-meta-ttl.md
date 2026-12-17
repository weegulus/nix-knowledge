+++
name = "nix-setting-narinfo-cache-meta-ttl"
description = "nix.conf setting narinfo-cache-meta-ttl -- The TTL in seconds for caching binary cache metadata (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-narinfo-cache-meta-ttl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: narinfo-cache-meta-ttl

`narinfo-cache-meta-ttl = ...` in nix.conf, `--narinfo-cache-meta-ttl` / `--option narinfo-cache-meta-ttl ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `604800` |  |
| nix 2.36.0 | yes | `604800` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `604800` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `604800` |  |
| nixdram 2.36.0-4 | yes | `604800` |  |
| nixsuper 2.35.0pre-b327961 | yes | `604800` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The TTL in seconds for caching binary cache metadata (i.e.
`/nix-cache-info`). This determines how long information about a
binary cache (such as its store directory, priority, and whether it
wants mass queries) is considered valid before being refreshed.
