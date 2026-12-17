+++
name = "nix-setting-store"
description = "nix.conf setting store -- The URL of the Nix store to use for most operations."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-store"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: store

`store = ...` in nix.conf, `--store` / `--option store ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"auto"` |  |
| nix 2.36.0 | yes | `"auto"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"auto"` |  |
| lix 2.95.4 | yes | `"auto"` |  |
| lix 2.96.0 | yes | `"auto"` |  |
| manix 2.37.0pre-5cc4538 | yes | `"auto"` |  |
| nixdram 2.36.0-4 | yes | `"auto"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"auto"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The [URL of the Nix store](https://nix.dev/manual/nix/latest/store/types/index.html#store-url-format)
to use for most operations.

See the
[Store Types](https://nix.dev/manual/nix/latest/store/types/index.html)
section of the manual for supported store types and settings.

Can be overridden by the [`NIX_REMOTE`](https://nix.dev/manual/nix/latest/command-ref/env-common.html#env-NIX_REMOTE) environment variable.

The default value is [`auto`](https://nix.dev/manual/nix/latest/store/types/index.html#auto).

## doc (lix 2.95.4, lix 2.96.0)

The [URL of the Nix store](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-help-stores.html#store-url-format)
to use for most operations.
See [`nix help-stores`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-help-stores.html)
for supported store types and settings.
