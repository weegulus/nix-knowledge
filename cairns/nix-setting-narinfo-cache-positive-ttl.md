+++
name = "nix-setting-narinfo-cache-positive-ttl"
description = "nix.conf setting narinfo-cache-positive-ttl -- The TTL in seconds for positive lookups."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-narinfo-cache-positive-ttl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: narinfo-cache-positive-ttl

`narinfo-cache-positive-ttl = ...` in nix.conf, `--narinfo-cache-positive-ttl` / `--option narinfo-cache-positive-ttl ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `2592000` |  |
| nix 2.36.0 | yes | `2592000` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `2592000` |  |
| lix 2.95.4 | yes | `2592000` |  |
| lix 2.96.0 | yes | `2592000` |  |
| manix 2.37.0pre-5cc4538 | yes | `2592000` |  |
| nixdram 2.36.0-4 | yes | `2592000` |  |
| nixsuper 2.35.0pre-b327961 | yes | `2592000` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The TTL in seconds for positive lookups. If a store path is queried
from a substituter, the result of the query is cached in the
local disk cache database including some of the NAR metadata. The
default TTL is a month, setting a shorter TTL for positive lookups
can be useful for binary caches that have frequent garbage
collection, in which case having a more frequent cache invalidation
would prevent trying to pull the path again and failing with a hash
mismatch if the build isn't reproducible.

## doc (lix 2.95.4, lix 2.96.0)

The TTL in seconds for positive lookups. If a store path is queried
from a substituter, the result of the query will be cached in the
local disk cache database including some of the NAR metadata. The
default TTL is a month, setting a shorter TTL for positive lookups
can be useful for binary caches that have frequent garbage
collection, in which case having a more frequent cache invalidation
would prevent trying to pull the path again and failing with a hash
mismatch if the build isn't reproducible.
