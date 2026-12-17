+++
name = "nix-setting-restrict-eval"
description = "nix.conf setting restrict-eval -- If set to `true`, the Nix evaluator doesn't allow access to any files outside of `builtins.nixPath`, or to URIs outside of `allowed-uris`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-restrict-eval"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: restrict-eval

`restrict-eval = ...` in nix.conf, `--restrict-eval` / `--option restrict-eval ...` on the command line.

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, the Nix evaluator doesn't allow access to any
files outside of
[`builtins.nixPath`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-nixPath),
or to URIs outside of
[`allowed-uris`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-allowed-uris).

## doc (determinate 3.24.5-main.59ec5e4)

If set to `true`, the Nix evaluator doesn't allow access to any
files outside of
[`builtins.nixPath`](@docroot@/language/builtins.md#builtins-nixPath)
or to URIs outside of
[`allowed-uris`](@docroot@/command-ref/conf-file.md#conf-allowed-uris).

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, the Nix evaluator will not allow access to any
files outside of the Nix search path (as set via the `NIX_PATH`
environment variable or the `-I` option), or to URIs outside of
[`allowed-uris`](../command-ref/conf-file.md#conf-allowed-uris).
The default is `false`.
