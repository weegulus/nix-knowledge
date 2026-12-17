+++
name = "nix-setting-fallback"
description = "nix.conf setting fallback -- If set to `true`, Nix falls back to building from source if a binary substitute fails."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-fallback", "build-fallback"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: fallback

`fallback = ...` in nix.conf, `--fallback` / `--option fallback ...` on the command line.

aliases: `build-fallback`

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
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, Nix falls back to building from source if a
binary substitute fails. This is equivalent to the `--fallback`
flag. The default is `false`.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, Lix will fall back to building from source if a
binary substitute fails. This is equivalent to the `--fallback`
flag. The default is `false`.
