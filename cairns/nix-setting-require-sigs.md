+++
name = "nix-setting-require-sigs"
description = "nix.conf setting require-sigs -- If set to `true` (the default), any non-content-addressed path added or copied to the Nix store (e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-require-sigs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: require-sigs

`require-sigs = ...` in nix.conf, `--require-sigs` / `--option require-sigs ...` on the command line.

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true` (the default), any non-content-addressed path added
or copied to the Nix store (e.g. when substituting from a binary
cache) must have a signature by a trusted key. A trusted key is one
listed in `trusted-public-keys`, or a public key counterpart to a
private key stored in a file listed in `secret-key-files`.

Set to `false` to disable signature checking and trust all
non-content-addressed paths unconditionally.

(Content-addressed paths are inherently trustworthy and thus
unaffected by this configuration option.)
