+++
name = "nix-setting-narinfo-cache-negative-ttl"
description = "nix.conf setting narinfo-cache-negative-ttl -- The TTL in seconds for negative lookups."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-narinfo-cache-negative-ttl"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: narinfo-cache-negative-ttl

`narinfo-cache-negative-ttl = ...` in nix.conf, `--narinfo-cache-negative-ttl` / `--option narinfo-cache-negative-ttl ...` on the command line.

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The TTL in seconds for negative lookups.
If a store path is queried from a [substituter](#conf-substituters) but was not found, a negative lookup is cached in the local disk cache database for the specified duration.

Set to `0` to force updating the lookup cache.

To wipe the lookup cache completely:

```shell-session
$ rm $HOME/.cache/nix/binary-cache-v*.sqlite*
# rm /root/.cache/nix/binary-cache-v*.sqlite*
```

## doc (determinate 3.24.5-main.59ec5e4)

The TTL in seconds for negative lookups.
If a store path is queried from a [substituter](#conf-substituters) but was not found, a negative lookup is cached in the local disk cache database for the specified duration.

Set to `0` to force updating the lookup cache.

To wipe the lookup cache completely:

```shell-session
$ rm $HOME/.cache/nix/binary-cache-*.sqlite*
# rm /root/.cache/nix/binary-cache-*.sqlite*
```

## doc (lix 2.95.4, lix 2.96.0)

The TTL in seconds for negative lookups. If a store path is queried
from a substituter but was not found, there will be a negative
lookup cached in the local disk cache database for the specified
duration.
