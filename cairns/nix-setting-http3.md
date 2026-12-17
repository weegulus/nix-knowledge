+++
name = "nix-setting-http3"
description = "nix.conf setting http3 -- Whether to try enabling HTTP/3 (QUIC)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-http3"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: http3

`http3 = ...` in nix.conf, `--http3` / `--option http3 ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

Whether to try enabling HTTP/3 (QUIC).
When enabled, Nix requests HTTP/3 and transparently falls back
to HTTP/2 or HTTP/1.1 for servers that do not support it.
This option has no effect unless the `nix` binary is linked
against a libcurl built with HTTP/3 (QUIC) support.

## doc (lix 2.95.4)

Whether to enable HTTP/3 support.

## doc (lix 2.96.0)

Whether to enable HTTP/3 support.
Enabling HTTP/3 support forcibly enables HTTP/2 as well; the `http2` will be ignored in this case.
