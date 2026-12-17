---
source: cairns/nixos-man-configuration-mattermost-using-the-mattermost-derivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-mattermost-using-the-mattermost-derivation

> NixOS manual, configuration/mattermost.chapter.md: Using the Mattermost derivation -- The nixpkgs `mattermost` derivation runs the entire test suite during the `checkPhase`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/mattermost.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-mattermost-derivation

## Using the Mattermost derivation {#sec-mattermost-derivation}

The nixpkgs `mattermost` derivation runs the entire test suite during the
`checkPhase`. This test suite is run with a live MySQL and Postgres database
instance in the sandbox. If you are building Mattermost, this can take a while,
especially if it is building on a resource-constrained system.

The following passthrus are designed to assist with enabling or disabling
the `checkPhase`:

- `mattermost.withTests`
- `mattermost.withoutTests`

The default (`mattermost`) is an alias for `mattermost.withTests`.

## Related cairns

- [[nix-reference]]
