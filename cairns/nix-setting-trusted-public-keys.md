+++
name = "nix-setting-trusted-public-keys"
description = "nix.conf setting trusted-public-keys -- A whitespace-separated list of public keys."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trusted-public-keys", "binary-cache-public-keys"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trusted-public-keys

`trusted-public-keys = ...` in nix.conf, `--trusted-public-keys` / `--option trusted-public-keys ...` on the command line.

aliases: `binary-cache-public-keys`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| nix 2.36.0 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| lix 2.95.4 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| lix 2.96.0 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| manix 2.37.0pre-5cc4538 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| nixdram 2.36.0-4 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `["cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A whitespace-separated list of public keys.

At least one of the following condition must be met
for Nix to accept copying a store object from another
Nix store (such as a [substituter](#conf-substituters)):

- the store object has been signed using a key in the trusted keys list
- the [`require-sigs`](#conf-require-sigs) option has been set to `false`
- the store URL is configured with `trusted=true`
- the store object is [content-addressed](https://nix.dev/manual/nix/latest/glossary.html#gloss-content-addressed-store-object)

## doc (lix 2.95.4, lix 2.96.0)

A whitespace-separated list of public keys.

At least one of the following condition must be met
for Lix to accept copying a store object from another
Nix store (such as a substituter):

- the store object has been signed using a key in the trusted keys list
- the [`require-sigs`](#conf-require-sigs) option has been set to `false`
- the store object is [output-addressed](https://docs.lix.systems/manual/lix/stable/glossary.html#gloss-output-addressed-store-object)
