+++
name = "nix-setting-http2"
description = "nix.conf setting http2 -- Whether to enable HTTP/2 support."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-http2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: http2

`http2 = ...` in nix.conf, `--http2` / `--option http2 ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to enable HTTP/2 support.

## doc (lix 2.96.0)

Whether to enable HTTP/2 support.
HTTP/2 support cannot be disabled if HTTP/3 support is enabled, the `http2` setting will be ignored in this case.
