+++
name = "nix-xp-daemon-trust-override"
description = "experimental feature daemon-trust-override -- Allow forcing trusting or not trusting clients with `nix-daemon`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-daemon-trust-override"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: daemon-trust-override

enable with `experimental-features = daemon-trust-override` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), determinate 3.24.5-main.59ec5e4, nixsuper 2.35.0pre-b327961)

Allow forcing trusting or not trusting clients with
`nix-daemon`. This is useful for testing, but possibly also
useful for various experiments with `nix-daemon --stdio`
networking.


Refer to [daemon-trust-override tracking issue](https://github.com/NixOS/nix/milestone/38) for feature tracking.

## doc (lix 2.95.4)

Allow forcing trusting or not trusting clients with
`nix-daemon`. This is useful for testing, but possibly also
useful for various experiments with `nix-daemon --stdio`
networking.

## what it gates

### nix 2.35.6+jobserver (live)

- flag `--default-trust` of `nix daemon`
- flag `--force-trusted` of `nix daemon`
- flag `--force-untrusted` of `nix daemon`

### determinate 3.24.5-main.59ec5e4

- flag `--default-trust` of `nix daemon`
- flag `--force-trusted` of `nix daemon`
- flag `--force-untrusted` of `nix daemon`

### lix 2.95.4

- flag `--default-trust` of `nix daemon`
- flag `--force-trusted` of `nix daemon`
- flag `--force-untrusted` of `nix daemon`

### nixsuper 2.35.0pre-b327961

- flag `--default-trust` of `nix daemon`
- flag `--force-trusted` of `nix daemon`
- flag `--force-untrusted` of `nix daemon`
