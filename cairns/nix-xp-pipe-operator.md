+++
name = "nix-xp-pipe-operator"
description = "experimental feature pipe-operator -- Enable new operators for function application to \"pipe\" arguments through a chain of functions similar to `lib.pipe`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-pipe-operator"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: pipe-operator

enable with `experimental-features = pipe-operator` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (lix 2.95.4, lix 2.96.0)

Enable new operators for function application to "pipe" arguments through a chain of functions similar to `lib.pipe`.
This implementation is based on Nix [RFC 148](https://github.com/NixOS/rfcs/pull/148).

Tracking issue: https://git.lix.systems/lix-project/lix/issues/438
