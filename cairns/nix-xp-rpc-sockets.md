+++
name = "nix-xp-rpc-sockets"
description = "experimental feature rpc-sockets -- Enable the experimental RPC sockets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-rpc-sockets"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: rpc-sockets

enable with `experimental-features = rpc-sockets` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | no |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (lix 2.96.0)

Enable the experimental RPC sockets. This makes the `lix-xp-1` daemon protocol available for clients.
Note that this feature only enables the *daemon* side of this features; clients always support all of
the protocols (although by default only the legacy sockets are tried without explicit configuration).
